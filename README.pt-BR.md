# ARA 1682 · Caderno de Laser e Fotônica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="150" alt="logo">

> Calcula a energia do fóton, a atenuação da fibra (0,2 dB/km) e a potência óptica que sobrevive à viagem pela fibra.

## O que faz

Energia do fóton E = 1240/λ eV; perda = 0,2 dB/km.

- Comprimento de onda (nm): `1550`
- Potência de entrada (mW): `10`
- Comprimento da fibra (km): `20`

Entradas da demo `[1550, 10, 20]` → **Potência de saída = 3.98107 mW**.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Como rodar

```sh
make serve   # http://127.0.0.1:16820
./bin/ara1682 demo
./bin/ara1682 calc exemplo/entrada.json
./bin/ara1682 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1682","porta":16820}` · `GET /api/demo` · `POST /api/calc` com `{"x":…,"y":…,"z":…}`.

## Testes

```sh
make check   # testes + demo + diff do grafico + exemplo
```
Os testes cobrem a fórmula central, a página trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor, preferência salva) e os três READMEs.

## Privacidade

Local e privado: escuta só em `127.0.0.1:16820`, só biblioteca padrão, zero dependências, sem CDN, sem telemetria, sem conta. A demo é determinística e offline (data de referência fixa 2026-12-18, entradas fictícias).

## Limites honestos

Caderno educacional — nunca olhe para um feixe de laser; siga as regras oficiais de segurança. Modelo educacional simplificado — as entradas não são validadas contra instrumentos reais e os resultados carregam a incerteza dos fatores declarados.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
