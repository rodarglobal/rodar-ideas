# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 23 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261128-1225.md`](docs/report/judge-20261128-1225.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 2d11h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- A CI do web está vermelha na `main` em `70a2414` e `f7c559f` (confirmado no Actions). O smoke e2e ainda espera `/dashboard`.
- O link `rodarglobal.github.io/rodar-mobile` dá 404 pela 12ª rodada. O deploy falha no `deploy-pages`, porque a Pages não está ativada, e o STATUS do mobile marca o link como Ok.
- A demo pública tem o Twilio ligado e `ligar_recebedor_na_aproximacao: true`. Confirmem que o 3º nível não disca para um número fictício que possa existir (X6).
- Novo e bom: a voz LiveKit real tem prova num celular (e2e 20/20), mas contra o backend local. O `/health` público ainda mostra `09e6a6b`.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 18/20 | Falta o vídeo. A regex de negação nova engole problema real ("não posso seguir porque quebrou"). As lacunas da fila continuam abertas. A 5e falha 1 em 4. O deploy de `73f69bd` ainda não está no `/health` | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 14/20 | A CI está vermelha (smoke e2e). O `ReceiverCallPhone` e o contrato do modo API estão sem teste. Falta o cache negativo da Routes API. A l.238 do README está desatualizada. Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 13/20 (judge projeto, em `55935a9`) | O link da demo dá 404, e o STATUS o marca como Ok. O e2e de voz real foi só local. O `.idea/` está versionado. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile o usa só atrás de flag, e o backend não valida o token. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre URLs públicas: a doca em uma frase, a voz real no celular (aproveitar o e2e 20/20), o painel em modo API com o escalonamento, o recebedor (o real em `/recebedor?ligacao=<id>` ou o simulado com rótulo) e a estadia em R$ com o OCOREN. Link no painel e nos READMEs (S5/X7; H4 3→6).
2. CI do web verde: atualizar `tests-e2e/smoke.spec.ts:13` para `/dashboard/mobile-demo`, navegar até `/dashboard` e confirmar no Actions (H2 6→7).
3. Link do mobile vivo (ativar a Pages ou apontar para `rodar-web-beta.vercel.app/mobile-web`) e uma rodada de "Testar ao vivo (LiveKit)" contra o CloudFront com o `sha` novo, registrada em `evidence/` (S4; H1 7→8).
4. Em 29/11: negação nos alertas sem atravessar conjunção, a mesma negação em `_FILA_NA_DOCA` e no ramo `complemento`, o cache negativo da Routes API e o teste do `ReceiverCallPhone` (protege H1 e H2).
5. Conferir o destino do PSTN Twilio em produção (X6), rodar `/registrar rodar-mobile` e `/registrar rodar-web`, registrar a troca Agora → LiveKit com `/adr` e tirar o `.idea/` do mobile.
