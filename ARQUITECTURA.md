# Arquitectura — Chizhevsky AI

Este documento describe el sistema real de `main`, no la visión completa del
README. La visión manda en el horizonte; la arquitectura manda en lo que hoy
se puede ejecutar y comprobar.

## Capas

```mermaid
flowchart TB
    subgraph Presentacion["Presentación"]
        Minimo["sistema_minimo_funcional.py<br/>Flask · puerto 27777"]
        Salud["cosmic_health_server.py<br/>Flask · puerto 27779 · simulado"]
        Dashboards["templates/<br/>dashboards HTML"]
    end

    subgraph Servicio["Servicio"]
        Integrador["chizhevsky_ai/integrator_chizhevsky.py"]
        Monitor["sistema_corregido.py<br/>monitor y alertas"]
        Bot["chizhevsky_ai/networks/telegram_bot/"]
    end

    subgraph Dominio["Dominio"]
        Cerebro["core/brain<br/>CosmicConsciousness"]
        Historico["historical_analysis<br/>correlador y base histórica"]
        Galactico["galactic_monitoring<br/>monitor y predictor"]
        Hematologia["core/hematology<br/>electrohemodinámica"]
    end

    subgraph Datos["Datos y fuentes"]
        NOAA["NOAA SWPC<br/>Kp real"]
        NASA["NASA DONKI<br/>llamaradas reales"]
        SQLite["Registro SQLite<br/>procedencia y huecos"]
        Simulado["Simulación etiquetada<br/>SIMULADO"]
    end

    Minimo --> Integrador
    Salud --> Simulado
    Dashboards --> Minimo
    Dashboards --> Salud
    Integrador --> Historico
    Integrador --> Galactico
    Integrador --> Cerebro
    Monitor --> NASA
    Monitor --> NOAA
    Monitor --> SQLite
    Monitor --> Bot
    Galactico --> NOAA
    Galactico --> Simulado
    Historico --> SQLite
```

## Flujo de un dato

```mermaid
flowchart LR
    Fuente{"¿Fuente real<br/>disponible?"}
    Real["Dato real<br/>fuente y timestamp"]
    Sim["Dato simulado<br/>etiqueta SIMULADO"]
    Registro["Registro y panel"]
    Alerta{"¿Riesgo alto<br/>y dato real?"}
    Telegram["Alerta Telegram"]
    Silencio["Sin alerta externa"]

    Fuente -->|Sí| Real
    Fuente -->|No| Sim
    Real --> Registro
    Sim --> Registro
    Registro --> Alerta
    Alerta -->|Sí| Telegram
    Alerta -->|No o simulado| Silencio
```

Regla: la simulación puede enseñar la interfaz, pero nunca disparar una
alerta ni presentarse como observación.

## Secuencia del monitor

```mermaid
sequenceDiagram
    participant M as sistema_corregido.py
    participant NASA as NASA DONKI
    participant NOAA as NOAA SWPC
    participant DB as SQLite
    participant TG as Telegram

    M->>NASA: pedir llamaradas
    M->>NOAA: pedir índice Kp
    alt Fuentes reales responden
        M->>M: calcular riesgo y etiquetar NASA_NOAA_REAL
    else Una fuente falla
        M->>M: generar simulación y etiquetar SIMULADO
    end
    M->>DB: guardar medición y fuente
    alt Riesgo alto con dato real
        M->>TG: enviar alerta con fuente
    else Riesgo simulado o bajo
        M->>M: registrar sin alertar fuera
    end
```

## Entradas verificadas

| Entrada | Estado | Nota |
|---|---|---|
| Paquete `chizhevsky_ai` | Arranca | Imprime activación |
| `ejecutar_chizhevsky_ai.py` | Arranca | Reporte con fuente etiquetada |
| `sistema_minimo_funcional.py` | Arranca | Flask, puerto 27777 |
| `cosmic_health_server.py` | Arranca | Flask, puerto 27779, métricas simuladas |
| `sistema_corregido.py` | Arranca | Monitor NASA/NOAA con caída simulada etiquetada |

## Deuda conocida

- Correlaciones históricas precargadas sin fuente ni método reproducible.
- Predictor con confianzas fijas y ciclos lejanos aleatorios.
- Servidores Flask de desarrollo, sin autenticación: solo localhost.
- Pruebas manuales en `tests/manual/`: no son tests automáticos de CI.

## Cotejo con la estructura supuesta del README

La estructura del README no existe con esas rutas en la raíz, pero gran parte
de su intención sí vive dentro del paquete `chizhevsky_ai/`. Moverla a
carpetas sueltas en raíz sería peor arquitectura: el paquete es la casa
correcta. El cotejo pieza a pieza:

| Supuesto en el README | Real hoy | Estado |
|---|---|---|
| `core/chizhevsky_core.py` | `chizhevsky_ai/core/brain/chizhevsky_core.py` | Existe |
| `core/solar_monitor.py` | `galactic_monitoring/galactic_monitor.py`, `core/solar_api/nasa_connector.py`, `sistema_corregido.py`, `scripts/adaptador_noaa.py` | Existe repartido |
| `core/correlation_engine.py` | `historical_analysis/chizhevsky_correlator.py` | Existe, con datos precargados sin fuente |
| `core/prediction_model.py` | `galactic_monitoring/solar_predictor.py`, `predictive_analytics/` | Existe, con confianzas fijas y azar en ciclos lejanos |
| `networks/telegram_bot.py` | `chizhevsky_ai/networks/telegram_bot/bot_core.py` | Existe |
| `networks/api_server.py` FastAPI | Servidores Flask `sistema_minimo_funcional.py` y `cosmic_health_server.py` | Parcial: hay API web, no FastAPI ni JWT |
| `networks/p2p_network.py` | — | No existe |
| `networks/encryption.py` | `chizhevsky_ai/core/encryption/cosmic_crypto.py` | Solo simulación: base64 con clave predecible, no cifrado real |
| `data/historical`, `solar_data`, `models`, `chizhevsky_library` | SQLite creada en tiempo de ejecución y `historical_database.py` | No existe como datos versionados ni biblioteca |
| `analysis/statistical_analysis.py` | — | No existe como módulo |
| `analysis/visualization_engine.py` | `templates/` dashboards HTML | Parcial |
| `analysis/historical_correlations.py` | `historical_analysis/` | Existe |
| `analysis/risk_assessment.py` | Regla de riesgo dentro de `sistema_corregido.py` y servidor de salud | Parcial, sin módulo ni contraste |
| `docs/chizhevsky_theories.md`, `api_documentation.md`, `user_manual.md`, `scientific_papers/` | `docs/INSTALACION.md`, `docs/README.md`, `ARQUITECTURA.md`, `ROADMAP.md`, `TODO.md` | Parcial |
| `tests/test_core.py`, `test_networks.py`, `test_analysis.py` | `tests/test_smoke.py` y `tests/manual/` | Parcial: humo y manuales, sin suites por capa |
| `scripts/setup_database.py`, `update_data.py`, `backup_system.py` | Instaladores, monitores, verificadores y `scripts/backup_apis.py` | Parcial, con otros nombres |
| `sistema_chizhevsky_corregido.py` | `ejecutar_chizhevsky_ai.py`, `sistema_corregido.py`, `python -m chizhevsky_ai` | Equivalente existe; la ruta del README no |
| `.env.example` en raíz | `.env.example` en raíz y `config/.env.example` | Existe |
| `requirements.txt`, `.gitignore`, `README.md` | En raíz | Existe |

Piezas reales que el README no dibuja: hematología y electrohemodinámica
(`core/hematology/`), integración hospitalaria (`hospital_integration/`),
panel de control (`config/panel_control.py`) y la documentación de comunidad.

Veredicto: la arquitectura supuesta existe como embrión dentro del paquete,
no como carpetas de raíz. Los huecos verdaderos son datos versionados con
fuente, API con autenticación, red P2P, cifrado real, análisis estadístico
reproducible y suites de tests por capa. Construirlos es trabajo nuevo, no
reordenar carpetas para que el dibujo coincida.
