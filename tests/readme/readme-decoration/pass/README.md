# Demo

A command-line tool that prints the weather.

[![CI](https://github.com/example/demo/actions/workflows/ci.yml/badge.svg)](https://github.com/example/demo/actions)

```console
$ demo vienna
Vienna  4 °C  light rain
```

## Install

```bash
pip install demo
```

## What it does

- Prints today's weather for a city
- Reads the API key from `DEMO_KEY`
- Caches answers for ten minutes
- Exits with status 2 when the city is unknown
