# Relatórios do judge

Gerados pelo workflow [`judge.yml`](../../.github/workflows/judge.yml) a cada push na `main` de
[rodar-backend](https://github.com/rodarglobal/rodar-backend), [rodar-web](https://github.com/rodarglobal/rodar-web),
[rodar-mobile](https://github.com/rodarglobal/rodar-mobile) e [rodar-keycloak](https://github.com/rodarglobal/rodar-keycloak).
Cada execução roda primeiro `/judge <repo>` no repo que disparou (nota em [`repos/<repo>/score.md`](../../repos/README.md)) e depois `/judge projeto` (skill e agente `judge`, rubrica de [`HACKATHON.md`](../../HACKATHON.md): H1-H4, 0-10 cada, 0-40)
sobre o estado atual dos quatro repositórios, não só do que disparou.

- **Último relatório:** [`LATEST.md`](LATEST.md) · resumo por repo: [`STATUS.md`](../../STATUS.md)
- **Rodar na mão:** aba *Actions* → *Judge* → *Run workflow*.
- A nota é uma estimativa de LLM: varia ±2 entre execuções sobre o mesmo código. Olhe a tendência, não um ponto.

## Histórico

| Quando (BRT) | Gatilho | Nota | Relatório |
|---|---|---|---|
| 2026-11-27 15:22 | rodar-web@97886f0 | 22/40 | [judge-20261127-1517.md](judge-20261127-1517.md) |
| 2026-11-27 15:27 | rodar-backend@f4a1bbd | 22/40 | [judge-20261127-1526.md](judge-20261127-1526.md) |
| 2026-11-27 15:31 | rodar-mobile@9d7cc33 | 22/40 | [judge-20261127-1530.md](judge-20261127-1530.md) |
| 2026-11-27 15:43 | rodar-web@b62e17c | 22/40 | [judge-20261127-1541.md](judge-20261127-1541.md) |
| 2026-11-27 16:04 | rodar-backend@7fe3475 | 22/40 | [judge-20261127-1602.md](judge-20261127-1602.md) |
| 2026-11-27 16:51 | rodar-backend@f45b6cc | 22/40 | [judge-20261127-1650.md](judge-20261127-1650.md) |
| 2026-11-27 17:01 | rodar-web@e6b1683 | 22/40 | [judge-20261127-1659.md](judge-20261127-1659.md) |
| 2026-11-27 20:18 | rodar-backend@2b0eb7e | 23/40 | [judge-20261127-2016.md](judge-20261127-2016.md) |
| 2026-11-27 20:50 | rodar-backend@e3a8879 | 23/40 | [judge-20261127-2048.md](judge-20261127-2048.md) |
| 2026-11-27 21:32 | rodar-backend@7c60ad2 | 23/40 | [judge-20261127-2130.md](judge-20261127-2130.md) |
| 2026-11-27 21:36 | rodar-web@2368b3c | 23/40 | [judge-20261127-2134.md](judge-20261127-2134.md) |
| 2026-11-27 21:45 | rodar-web@830d6a4 | 23/40 | [judge-20261127-2143.md](judge-20261127-2143.md) |
| 2026-11-27 21:56 | rodar-backend@25dcce7 | 23/40 | [judge-20261127-2154.md](judge-20261127-2154.md) |
| 2026-11-27 22:36 | rodar-backend@bdc14e5 | 23/40 | [judge-20261127-2234.md](judge-20261127-2234.md) |
| 2026-11-27 23:07 | rodar-backend@f630043 | 23/40 | [judge-20261127-2305.md](judge-20261127-2305.md) |
| 2026-11-27 23:37 | rodar-backend@c9c040c | 23/40 | [judge-20261127-2336.md](judge-20261127-2336.md) |
| 2026-11-27 23:58 | rodar-backend@eec39ea | 23/40 | [judge-20261127-2356.md](judge-20261127-2356.md) |
| 2026-11-28 00:21 | rodar-backend@8b3f0d4 | 23/40 | [judge-20261128-0020.md](judge-20261128-0020.md) |
| 2026-11-28 00:59 | rodar-backend@4d01768 | 23/40 | [judge-20261128-0057.md](judge-20261128-0057.md) |
| 2026-11-28 01:12 | rodar-mobile@91ad99e | 23/40 | [judge-20261128-0110.md](judge-20261128-0110.md) |
| 2026-11-28 08:45 | rodar-backend@62076bd | 23/40 | [judge-20261128-0843.md](judge-20261128-0843.md) |
| 2026-11-28 08:58 | rodar-backend@d8af042 | 23/40 | [judge-20261128-0856.md](judge-20261128-0856.md) |
| 2026-11-28 09:01 | rodar-backend@8b303db | 23/40 | [judge-20261128-0900.md](judge-20261128-0900.md) |
| 2026-11-28 09:21 | rodar-backend@a51e4e3 | 23/40 | [judge-20261128-0919.md](judge-20261128-0919.md) |
| 2026-11-28 09:33 | rodar-backend@09e6a6b | 23/40 | [judge-20261128-0931.md](judge-20261128-0931.md) |
| 2026-11-28 10:13 | rodar-web@adea4d5 | 23/40 | [judge-20261128-1010.md](judge-20261128-1010.md) |
| 2026-11-28 10:54 | rodar-web@18f0e2a | 23/40 | [judge-20261128-1052.md](judge-20261128-1052.md) |
| 2026-11-28 11:33 | rodar-web@70a2414 | 22/40 | [judge-20261128-1131.md](judge-20261128-1131.md) |
| 2026-11-28 12:27 | rodar-backend@73f69bd | 23/40 | [judge-20261128-1225.md](judge-20261128-1225.md) |
| 2026-11-28 12:37 | rodar-mobile@cd9f62e | 24/40 | [judge-20261128-1235.md](judge-20261128-1235.md) |
| 2026-11-28 13:14 | rodar-backend@66e13fb | 24/40 | [judge-20261128-1312.md](judge-20261128-1312.md) |
| 2026-11-28 14:01 | rodar-backend@a68df4e | 24/40 | [judge-20261128-1358.md](judge-20261128-1358.md) |
| 2026-11-28 17:30 | rodar-backend@bd28856 | 24/40 | [judge-20261128-1727.md](judge-20261128-1727.md) |
| 2026-11-28 20:59 | rodar-web@7421afa | 24/40 | [judge-20261128-2057.md](judge-20261128-2057.md) |
| 2026-11-29 00:28 | rodar-web@8f687f7 | 24/40 | [judge-20261129-0026.md](judge-20261129-0026.md) |
| 2026-11-29 20:42 | rodar-backend@091fa5b | 24/40 | [judge-20261129-2040.md](judge-20261129-2040.md) |
| 2026-11-29 21:08 | rodar-backend@98774e6 | 24/40 | [judge-20261129-2106.md](judge-20261129-2106.md) |
| 2026-11-29 21:44 | rodar-backend@eb2109e | 24/40 | [judge-20261129-2142.md](judge-20261129-2142.md) |
| 2026-11-29 22:34 | rodar-backend@ba5c80f | 24/40 | [judge-20261129-2232.md](judge-20261129-2232.md) |
| 2026-11-29 22:51 | rodar-web@033c898 | 24/40 | [judge-20261129-2249.md](judge-20261129-2249.md) |
| 2026-11-29 23:11 | rodar-backend@9e38349 | 25/40 | [judge-20261129-2309.md](judge-20261129-2309.md) |
| 2026-11-29 23:18 | rodar-backend@51ae3c5 | 25/40 | [judge-20261129-2316.md](judge-20261129-2316.md) |
| 2026-11-29 23:26 | rodar-web@7432537 | 25/40 | [judge-20261129-2324.md](judge-20261129-2324.md) |
| 2026-11-29 23:49 | rodar-web@27b37b4 | 25/40 | [judge-20261129-2347.md](judge-20261129-2347.md) |
| 2026-11-30 08:36 | rodar-backend@617bcd6 | 24/40 | [judge-20261130-0834.md](judge-20261130-0834.md) |
| 2026-11-30 09:31 | rodar-backend@957486d | 24/40 | [judge-20261130-0929.md](judge-20261130-0929.md) |
| 2026-11-30 09:41 | rodar-web@5a27acd | 25/40 | [judge-20261130-0939.md](judge-20261130-0939.md) |
| 2026-11-30 09:45 | rodar-backend@933556e | 25/40 | [judge-20261130-0944.md](judge-20261130-0944.md) |
| 2026-11-30 10:25 | rodar-web@4d9ea6f | 25/40 | [judge-20261130-1023.md](judge-20261130-1023.md) |
| 2026-11-30 16:45 | rodar-web@d8041b4 | 25/40 | [judge-20261130-1643.md](judge-20261130-1643.md) |
| 2026-11-30 16:54 | rodar-backend@8dcf944 | 25/40 | [judge-20261130-1652.md](judge-20261130-1652.md) |
| 2026-11-30 18:56 | rodar-web@17c8489 | 25/40 | [judge-20261130-1854.md](judge-20261130-1854.md) |
| 2026-11-30 19:05 | rodar-mobile@acf2440 | 25/40 | [judge-20261130-1903.md](judge-20261130-1903.md) |
| 2026-11-30 19:14 | rodar-backend@03f5f28 | 25/40 | [judge-20261130-1912.md](judge-20261130-1912.md) |
| 2026-11-30 19:43 | rodar-backend@cf667a3 | 25/40 | [judge-20261130-1941.md](judge-20261130-1941.md) |
| 2026-11-30 19:48 | rodar-web@620ee7e | 25/40 | [judge-20261130-1946.md](judge-20261130-1946.md) |
| 2026-11-30 19:56 | rodar-mobile@647743f | 25/40 | [judge-20261130-1954.md](judge-20261130-1954.md) |
| 2026-11-30 20:06 | rodar-web@b06a1a6 | 27/40 | [judge-20261130-2004.md](judge-20261130-2004.md) |
| 2026-11-30 20:55 | rodar-web@248b065 | 27/40 | [judge-20261130-2053.md](judge-20261130-2053.md) |
| 2026-11-30 23:14 | rodar-web@559ca8a | 27/40 | [judge-20261130-2312.md](judge-20261130-2312.md) |
| 2026-12-12 11:26 | manual (final; monorepo rodar@de6a288) | 28/40 | [judge-20261212-1126.md](judge-20261212-1126.md) |
| 2026-12-12 11:42 | rodar-web@aa1bf7b | 28/40 | [judge-20261212-1140.md](judge-20261212-1140.md) |
| 2026-12-12 12:01 | rodar-web@bbcdbe5 | 27/40 | [judge-20261212-1159.md](judge-20261212-1159.md) |
| 2026-12-12 12:27 | rodar-web@5713b0f | 28/40 | [judge-20261212-1225.md](judge-20261212-1225.md) |
| 2026-12-12 13:15 | rodar-web@30ef756 | 28/40 | [judge-20261212-1313.md](judge-20261212-1313.md) |
| 2026-12-12 13:33 | rodar-web@064bcda | 28/40 | [judge-20261212-1330.md](judge-20261212-1330.md) |
| 2026-12-12 13:39 | rodar-web@010ba34 | 28/40 | [judge-20261212-1337.md](judge-20261212-1337.md) |
| 2026-12-12 13:59 | rodar-web@58262ce | 28/40 | [judge-20261212-1357.md](judge-20261212-1357.md) |
| 2026-12-12 14:11 | rodar-web@65c091c | 28/40 | [judge-20261212-1409.md](judge-20261212-1409.md) |
