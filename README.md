# ARA 1682 · Laser and Photonics Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="150" alt="logo">

> Computes photon energy, fiber attenuation (0.2 dB/km) and the optical power that survives the trip through the fiber.

## What it does

Photon energy E = 1240/λ eV; loss = 0.2 dB/km.

- Wavelength (nm): `1550`
- Input power (mW): `10`
- Fiber length (km): `20`

Demo inputs `[1550, 10, 20]` → **Output power = 3.98107 mW**.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Run it

```sh
make serve   # http://127.0.0.1:16820
./bin/ara1682 demo
./bin/ara1682 calc exemplo/entrada.json
./bin/ara1682 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1682","porta":16820}` · `GET /api/demo` · `POST /api/calc` with `{"x":…,"y":…,"z":…}`.

## Tests

```sh
make check   # tests + demo + grafico diff + example
```
Tests cover the core formula, the trilingual page (EN/PT/ES dictionaries with identical keys, selector, saved preference) and the three READMEs.

## Privacy

Local-first and private: binds only to `127.0.0.1:16820`, standard library only, zero dependencies, no CDN, no telemetry, no account. The demo is deterministic and offline (fixed reference date 2026-12-18, fictional inputs).

## Honest limits

Educational notebook only — never look into a laser beam; follow official laser-safety rules. Simplified educational model — inputs are not validated against real instruments and results carry the uncertainty of the stated factors.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
