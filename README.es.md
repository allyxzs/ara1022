# ARA 1022 — Atlas de Calidad del Aire

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Un mapa de niebla clicable de barrios, fichas de ICA y fuentes probables.

## Qué hace
Mapea lecturas de ICA por barrio en una cuadrícula, calcula el promedio de la ciudad, ordena puntos críticos y muestra una ficha por barrio con la fuente probable.

## Ejemplo (demo)
```bash
./bin/ara1022 demo
./bin/ara1022 atlas exemplo/neighborhoods.json
```
```text
{
  "date": "2026-12-17",
  "neighborhoods": [
    {
      "name": "Old Town",
      "x": 0,
      "y": 0,
      "aqi": 88,
      "category": "Moderate",
      "source": "traffic"
    },
    {
      "name": "Riverside",
      "x": 1,
      "y": 0,
      "aqi": 54,
      "category": "Moderate",
      "source": "river breeze"
    },
    {
      "name": "Industrial Park",
      "x": 2,
      "y": 0,
      "aqi": 161,
      "category": "Unhealthy",
      "source": "industry"
    },
    {
      "name": "University",
      "x": 0,
      "y": 1,
      "aqi": 67,
      "category": "Moderate",
      "source": "traffic"
    },
    {
      "name": "Market",
      "x": 1,
      "y": 1,
      "aqi": 112,
      "category": "Unhealthy for sensitive groups",
      "source": "delivery trucks"
    },
    {
      "name": "Botanical",
      "x": 2,
      "y": 1,
      "aqi": 39,
      "category": "Good",
      "source": "green cover"
    },
    {
      "name": "Airport Rd",
      "x": 0,
      "y": 2,
      "aqi": 143,
      "category": "Unhealthy for sensitive groups",
      "source": "aviation + traffic"
    },
    {
      "name": "Suburb North",
      "x": 1,
      "y": 2,
      "aqi": 48,
      "category": "Good",
      "source": "residential"
    },
    {
      "name": "Portside",
      "x": 2,
      "y": 2,
      "aqi": 128,
      "category": "Unhealthy for sensitive groups",
      "source": "port dust"
    }
  ],
  "average_aqi": 93.3,
  "hotspots": [
    "Industrial Park",
    "Airport Rd",
    "Portside",
    "Market"
  ],
  "cleanest": "Botanical",
  "count": 9
}
```

![Captura de la interfaz](assets/print.png)

## Gráfico generado por el propio código
![grafico](assets/grafico.svg)

## Cómo ejecutar
```bash
./bin/ara1022 serve   # http://127.0.0.1:10220
./bin/ara1022 --version
make check
```
Python, standard library only, zero dependencies. Interface in English, Portuguese and Spanish (selector, saved preference, English by default).

## API
- `GET /api/health` → `{"ok":true,"agente":"ara1022","porta":10220}`
- `GET /api/demo`
- `POST /api/atlas` with the JSON shape of `exemplo/neighborhoods.json`

## Pruebas
```bash
make test
make check   # tests + deterministic grafico.svg diff + demo + example
```

## Privacidad
Local and private: binds only `127.0.0.1:10220`, no external network, no CDN, no telemetry.

## Límites honestos
Límites honestos: estimaciones educativas y locales a partir de los datos que usted aporta. No reemplaza a organismos oficiales de calidad del aire, orientación médica ni de emergencia. Los datos de la demo son ficticios y fijos (2026-12-17). Nada sale de su máquina.

## Licencia
MIT © 2026 allyxzs
