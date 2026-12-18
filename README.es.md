# ARA 1682 · Cuaderno de Láser y Fotónica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="150" alt="logo">

> Calcula la energía del fotón, la atenuación de la fibra (0,2 dB/km) y la potencia óptica que sobrevive al viaje por la fibra.

## Qué hace

Energía del fotón E = 1240/λ eV; pérdida = 0,2 dB/km.

- Longitud de onda (nm): `1550`
- Potencia de entrada (mW): `10`
- Longitud de la fibra (km): `20`

Entradas de la demo `[1550, 10, 20]` → **Potencia de salida = 3.98107 mW**.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make serve   # http://127.0.0.1:16820
./bin/ara1682 demo
./bin/ara1682 calc exemplo/entrada.json
./bin/ara1682 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1682","porta":16820}` · `GET /api/demo` · `POST /api/calc` con `{"x":…,"y":…,"z":…}`.

## Pruebas

```sh
make check   # pruebas + demo + diff del gráfico + ejemplo
```
Las pruebas cubren la fórmula central, la página trilingüe (diccionarios EN/PT/ES con claves idénticas, selector, preferencia guardada) y los tres README.

## Privacidad

Local y privado: escucha solo en `127.0.0.1:16820`, solo biblioteca estándar, cero dependencias, sin CDN, sin telemetría, sin cuenta. La demo es determinista y offline (fecha de referencia fija 2026-12-18, entradas ficticias).

## Límites honestos

Cuaderno educativo — nunca mires un haz láser; sigue las reglas oficiales de seguridad. Modelo educativo simplificado — las entradas no se validan contra instrumentos reales y los resultados llevan la incertidumbre de los factores declarados.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
