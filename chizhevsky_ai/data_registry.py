"""Registro reproducible Sol-Campo-Vida.

Cada observación guarda fuente, variable, marca temporal, valor, unidad,
tipo (real, previsión, simulado o hipótesis), momento de descarga y versión
del parser. Medir antes de interpretar: sin procedencia no hay dato.
"""

from __future__ import annotations

import csv
import io
import json
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

PARSER_VERSION = "1"
KINDS = {"real", "prevision", "simulado", "hipotesis"}


@dataclass(frozen=True)
class Observation:
    source: str
    variable: str
    timestamp: str
    value: float
    unit: str
    kind: str = "real"
    retrieved_at: str = ""
    parser_version: str = PARSER_VERSION

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError(f"tipo desconocido: {self.kind}")
        datetime.fromisoformat(self.timestamp.replace("Z", "+00:00"))


class Registry:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS observations (
                source TEXT NOT NULL,
                variable TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                value REAL NOT NULL,
                unit TEXT NOT NULL,
                kind TEXT NOT NULL,
                retrieved_at TEXT NOT NULL,
                parser_version TEXT NOT NULL,
                UNIQUE(source, variable, timestamp, kind)
            )
            """
        )
        self.conn.commit()

    def add(self, observations) -> int:
        rows = [
            (
                o.source, o.variable, o.timestamp, o.value, o.unit, o.kind,
                o.retrieved_at or datetime.now(timezone.utc).isoformat(),
                o.parser_version,
            )
            for o in observations
        ]
        before = self.conn.total_changes
        self.conn.executemany(
            "INSERT OR IGNORE INTO observations VALUES (?,?,?,?,?,?,?,?)", rows
        )
        self.conn.commit()
        return self.conn.total_changes - before

    def query(self, source=None, variable=None, kind=None):
        sql = "SELECT source,variable,timestamp,value,unit,kind,retrieved_at,parser_version FROM observations"
        clauses, params = [], []
        for column, value in (("source", source), ("variable", variable), ("kind", kind)):
            if value is not None:
                clauses.append(f"{column}=?")
                params.append(value)
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY timestamp"
        return [Observation(*row) for row in self.conn.execute(sql, params)]

    def gaps(self, source, variable, expected_step: timedelta):
        """Huecos mayores que el paso esperado entre observaciones reales."""
        rows = self.query(source=source, variable=variable, kind="real")
        found = []
        for previous, current in zip(rows, rows[1:]):
            start = datetime.fromisoformat(previous.timestamp.replace("Z", "+00:00"))
            end = datetime.fromisoformat(current.timestamp.replace("Z", "+00:00"))
            if end - start > expected_step:
                found.append((previous.timestamp, current.timestamp))
        return found

    def close(self):
        self.conn.close()


def parse_noaa_kp(payload, retrieved_at=""):
    """NOAA SWPC planetary K-index: lista de listas o de objetos."""
    observations = []
    rows = payload[1:] if payload and isinstance(payload[0], list) else payload
    for row in rows:
        if isinstance(row, dict):
            timestamp = row.get("time_tag") or row.get("timestamp")
            value = row.get("kp_index", row.get("Kp", row.get("kp")))
        else:
            timestamp, value = row[0], row[1]
        if timestamp is None or value is None:
            continue
        stamp = str(timestamp).replace(" ", "T")
        if not stamp.endswith(("Z", "+00:00")):
            stamp += "Z"
        observations.append(
            Observation("NOAA_SWPC", "kp_index", stamp, float(value), "Kp",
                        retrieved_at=retrieved_at)
        )
    return observations


def parse_silso_monthly(text, retrieved_at=""):
    """SILSO SN_m_tot_V2.0: año, mes, año decimal, media mensual, ..."""
    observations = []
    for row in csv.reader(io.StringIO(text), delimiter=";"):
        if len(row) < 4:
            continue
        try:
            year, month, value = int(row[0]), int(row[1]), float(row[3])
        except ValueError:
            continue
        if value < 0:
            continue
        observations.append(
            Observation(
                "SILSO", "sunspot_number_monthly",
                f"{year:04d}-{month:02d}-01T00:00:00Z", value, "SN",
                retrieved_at=retrieved_at,
            )
        )
    return observations


def parse_nasa_donki_flares(payload, retrieved_at=""):
    """NASA DONKI FLR: una observación por llamarada; la clase (C1.6, M2.3…)
    viaja en la unidad para no perder la letra."""
    observations = []
    for flare in payload or []:
        peak = flare.get("peakTime") or flare.get("beginTime")
        if not peak:
            continue
        stamp = str(peak)
        if not stamp.endswith(("Z", "+00:00")):
            stamp += "Z"
        observations.append(
            Observation("NASA_DONKI", "solar_flare_event", stamp, 1.0,
                            str(flare.get("classType") or "evento"),
                        retrieved_at=retrieved_at)
        )
    return observations


def manifest():
    return {
        "parser_version": PARSER_VERSION,
        "sources": [
            {
                "id": "NOAA_SWPC",
                "variable": "kp_index",
                "url": "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json",
                "kind": "real",
            },
            {
                "id": "SILSO",
                "variable": "sunspot_number_monthly",
                "url": "https://www.sidc.be/silso/DATA/SN_m_tot_V2.0.csv",
                "kind": "real",
            },
            {
                "id": "NASA_DONKI",
                "variable": "solar_flare_event",
                "url": "https://ccmc.gsfc.nasa.gov/DONKI-API/get/FLR",
                "kind": "real",
            },
        ],
        "kinds": sorted(KINDS),
        "rule": "sin procedencia no hay dato; simulado nunca se mezcla con real",
    }


if __name__ == "__main__":
    print(json.dumps(manifest(), indent=2, ensure_ascii=False))


def parse_glocaem_pg(text, station="evora", retrieved_at=""):
    """GloCAEM (CEDA) BADC-CSV: gradiente de potencial atmosférico.

    Se busca la columna de PG por nombre (potential_gradient / pg) y la
    marca temporal (date/time o timestamp). Valores de relleno
    (<= -999) se descartan. La descarga desde CEDA exige cuenta
    registrada; este parser trabaja sobre el fichero ya descargado,
    nunca inventa el dato.
    """
    lines = [ln for ln in text.splitlines() if ln.strip()]
    header_idx = None
    for i, line in enumerate(lines):
        low = line.lower()
        if low.startswith("year,") or "potential_gradient" in low:
            header_idx = i
            break
    if header_idx is None:
        return []
    columns = [c.strip().lower() for c in lines[header_idx].split(",")]
    pg_col = next((i for i, c in enumerate(columns)
                   if "potential" in c or c == "pg"), None)
    if pg_col is None:
        return []
    time_cols = [i for i, c in enumerate(columns)
                 if c in ("date", "time", "timestamp", "datetime")]
    ymdhms = all(c in columns for c in
                 ("year", "mon", "day", "hour", "minute", "second"))
    observations = []
    for row in csv.reader(lines[header_idx + 1:]):
        if len(row) <= pg_col:
            continue
        try:
            value = float(row[pg_col])
        except ValueError:
            continue
        if value <= -999:
            continue
        if ymdhms:
            parts = [int(float(row[columns.index(c)])) for c in
                     ("year", "mon", "day", "hour", "minute", "second")]
            stamp_raw = "%04d-%02d-%02d %02d:%02d:%02d" % tuple(parts)
        else:
            stamp_raw = " ".join(row[i].strip() for i in time_cols).strip()
        stamp = stamp_raw.replace("/", "-").replace(" ", "T")
        if "T" not in stamp:
            stamp += "T00:00:00"
        if not stamp.endswith(("Z", "+00:00")):
            stamp += "Z"
        try:
            observations.append(
                Observation(f"GLOCAEM_{station.upper()}",
                            "potential_gradient", stamp, value, "V/m",
                            retrieved_at=retrieved_at)
            )
        except ValueError:
            continue
    return observations
