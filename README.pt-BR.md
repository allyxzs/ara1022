# ARA 1022 — Atlas de Qualidade do Ar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Um mapa de névoa clicável de bairros, fichas de IQA e fontes prováveis.

## O que faz
Mapeia leituras de IQA por bairro numa grade, calcula a média da cidade, ordena pontos críticos e mostra uma ficha por bairro com a fonte provável.

## Exemplo (demo)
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

![Print da interface](assets/print.png)

## Gráfico gerado pelo próprio código
![grafico](assets/grafico.svg)

## Como rodar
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

## Testes
```bash
make test
make check   # tests + deterministic grafico.svg diff + demo + example
```

## Privacidade
Local and private: binds only `127.0.0.1:10220`, no external network, no CDN, no telemetry.

## Limites honestos
Limites honestos: estimativas educativas e locais a partir dos dados que você fornece. Não substitui órgãos oficiais de qualidade do ar, orientação médica ou de emergência. Dados da demo são fictícios e fixos (2026-12-17). Nada sai da sua máquina.

## Licença
MIT © 2026 allyxzs
