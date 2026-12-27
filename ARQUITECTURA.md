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
        SQLite["SQLite local"]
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

- Muchas variantes `sistema_*` duplicadas en raíz y copias de seguridad.
- Correlaciones históricas precargadas sin fuente ni método reproducible.
- Predictor con confianzas fijas y ciclos lejanos aleatorios.
- Servidores Flask de desarrollo, sin autenticación: solo localhost.
- Logs y `egg-info` versionados pese a las reglas de `.gitignore`.
