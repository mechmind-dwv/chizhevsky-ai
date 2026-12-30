"""Parser GloCAEM PG con fixture sintético etiquetado como tal."""
from chizhevsky_ai.data_registry import parse_glocaem_pg

FIXTURE = """# BADC-CSV fixture sintético para test, no es dato real
date,time,potential_gradient,temperature
2019-01-02,00:00:00,112.5,4.1
2019-01-02,00:01:00,-9999,4.0
2019-01-02,00:02:00,98.0,3.9
"""


def test_parse_glocaem_pg_descarta_relleno():
    obs = parse_glocaem_pg(FIXTURE)
    assert len(obs) == 2
    assert obs[0].source == "GLOCAEM_EVORA"
    assert obs[0].variable == "potential_gradient"
    assert obs[0].value == 112.5
    assert obs[0].unit == "V/m"
    assert obs[0].kind == "real"
    assert obs[0].timestamp.startswith("2019-01-02T00:00:00")


def test_parse_glocaem_sin_cabecera_devuelve_vacio():
    assert parse_glocaem_pg("sin,columnas\n1,2\n") == []


def test_parse_glocaem_formato_real_evora():
    # Cabecera real BADC-CSV de Évora (verificada 2026-12-30)
    texto = """long_name,PG,potential gradient - 5min mean,V/m
data,
Year,Mon,Day,Hour,Minute,Second,PG,Jz
2019,1,2,8,21,0,73.2,
2019,1,2,8,22,0,75.7,
enddata,
"""
    obs = parse_glocaem_pg(texto)
    assert len(obs) == 2
    assert obs[0].timestamp == "2019-01-02T08:21:00Z"
    assert obs[0].value == 73.2
