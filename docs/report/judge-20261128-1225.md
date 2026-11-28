# Judge: RODAR (projeto), 2026-11-28 12:25

Gatilho: push na main de rodar-backend 73f69bd por HenryFacens. Repositórios avaliados (clonados em ../): rodar-backend 73f69bd, rodar-web f7c559f, rodar-mobile 55935a9, rodar-keycloak de1817a.

**Nota estimada: 23 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 3 RISCOS (X7 sem vídeo, S4 com o link do mobile em 404, X6 com Twilio ligado na demo pública) · Prazo: faltam 2d11h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-1131](judge-20261128-1131.md), 22/40): a nota **sobe 1**, de 22 para 23, em H1. Entraram 12 commits nos três repos:
- **mobile, 8 commits (`91ad99e` → `55935a9`):** o principal é o `7ac6503`, um **e2e no celular com voz LiveKit real, 20 de 20 etapas**, num Samsung A15 com Dev Build. O documento é `docs/E2E-CELULAR.md` e tem capturas. Isso derruba o RISCO "voz nativa sem prova em aparelho". O `8d52a95` corrige a queda da voz a cada aviso proativo e tem teste (`agentParticipant.ts`). O `4bd8793` mostra a estadia final do backend na descarga. O `repos/rodar-mobile/score.md` é de `91ad99e`, 8 commits atrás: conferi o repo eu mesmo (ver *Nota por repositório*).
- **backend, 3 commits:** são os fixes do LiveKit `remove()` e da negação nos alertas, achados no mesmo e2e. O `score.md` foi refeito agora, em `73f69bd`, e dá **18/20**. Aceito.
- **web, 1 commit (`f7c559f`):** só o README (totais de testes e link para o e2e). O smoke e2e continua quebrado.

**Conferido às 12h25 (-03):**
- **CI do web vermelha, confirmada no GitHub Actions** em `70a2414` e em `f7c559f`. O passo que falha é "E2E (Playwright, Demo sem backend)". `tests-e2e/smoke.spec.ts:13` ainda espera `/\/dashboard$/`, mas `src/app/router.tsx:37` manda a Demo para `/dashboard/mobile-demo`.
- **Deploy da Pages do mobile falhou** em `55935a9`, no passo `actions/deploy-pages@v4`. O build passa, mas a Pages não está ativada no repo. `https://rodarglobal.github.io/rodar-mobile/` dá **404 pela 12ª rodada**.
- A CI do mobile deu success em `55935a9`. A CI do backend em `73f69bd` estava em andamento.
- `https://d3fy4m7zwukr3x.cloudfront.net/health` responde 200, com `ok`, `banco_ok`, `llm_upstream` e `auth_obrigatoria`, mas ainda com **`sha: "09e6a6b"`**: o fix do LiveKit ainda não está no ar. Mostra também `twilio_configurado: true`, `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`.
- `rodar-web-beta.vercel.app/home` e `/mobile-web` responderam 200.
- `rodar-web/src/features/fleet/components/FleetMap.tsx:123` continua sem cache negativo.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe.** Nenhum dos quatro READMEs tem o link. Backend (l.44), web (l.39) e mobile (l.38) ainda têm o comentário-lembrete. Sem o vídeo, o projeto é desclassificado. Faltam 2d11h.
- **RISCO H2 (confirmado): a CI do web está vermelha na `main`**, e o README do web manda o júri olhar o badge no topo. Se ficar assim em 30/11 23h59, o último commit avaliado tem um X vermelho, e isso não tem conserto depois de 01/12 (X8).
- **RISCO S4/H1: o link da demo do mobile dá 404 (12ª rodada).** Está no README do mobile (l.31 e l.261), e `repos/rodar-mobile/STATUS.md` l.51 continua marcando esse link como **Ok**: o STATUS está desatualizado. O deploy falha porque a Pages não está ativada. Há duas saídas:
  - ativar a Pages (Settings → Pages → Source: GitHub Actions) e rodar o `demo-pages.yml` de novo;
  - ou trocar o link por `https://rodar-web-beta.vercel.app/mobile-web`, que já está no ar.
- **RISCO X6, precisa de humano: a demo pública pode fazer uma ligação telefônica real.**
  - O `/health` de produção mostra `twilio_configurado: true` e `ligar_recebedor_na_aproximacao: true`.
  - O próprio `docs/E2E-CELULAR.md` avisa que, sem o CCO assumir a Task, o terceiro nível disca de verdade.
  - Se um jurado deixar a demo correr, o número fictício `+5519900000002` pode existir e ser de alguém.
  - Confirmem que, em produção, o destino é um número do time ou que o PSTN está desligado.
- **RISCO H1: o e2e de voz real rodou contra o backend local, não contra a AWS.** O documento declara isso, o que é honesto. Mas o júri vê a demo pública, e nela a voz real só aparece no botão opcional **Testar ao vivo (LiveKit)** do `/mobile-web`. Esse botão não tem prova desta rodada.
- **RISCO H1/H3, sem mudança: o recebedor do painel é encenação.** O `ReceiverCallPhone` monta a transcrição no navegador. A sala real em `RECEBEDOR_MODO=rtc` continua sem ninguém que a receba no painel. No vídeo, rotulem como simulação ou abram `/recebedor?ligacao=<id>` numa segunda aba.
- **Novo no backend (do `score.md`):** a regex de negação de `c256045` engole problema real. "não posso seguir porque quebrou" vira `info`. Um falso negativo em alerta crítico é pior que o falso positivo que o commit corrigiu.
- **READMEs que a realidade desmente (H2):** a l.238 do web diz que "o deploy usa o modo Demo: não chama uma API real", mas o `/mobile-web` tem voz real e o painel tem "Conectar à API". Os totais de testes agora batem nos três READMEs (721 = 435 + 146 + 140).
- **Sem mudança:**
  - o contrato API↔web segue sem teste;
  - o `ReceiverCallPhone` segue sem teste;
  - o `.idea/` continua versionado no mobile;
  - a 5e do backend falha 1 em 4, e as lacunas da fila (`_FILA_NA_DOCA`, `tasks.py:283`) continuam abertas.
- **STATUS desatualizado:**
  - `repos/rodar-mobile/STATUS.md` l.51 marca como **Ok** um link em 404;
  - `repos/rodar-web/STATUS.md` segue sem citar `70a2414` e a CI vermelha.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 73f69bd | 9 | 9 | **18** | `repos/rodar-backend/score.md` (12h23, mesmo commit) |
| rodar-web | f7c559f | 8 | 6 | **14** | `repos/rodar-web/score.md` é de `70a2414`. O único commit novo é de docs, e a CI vermelha está confirmada no Actions. Mantém |
| rodar-mobile | 55935a9 | 6 | 7 | **13** | Conferido pelo judge projeto, porque o `score.md` é de `91ad99e`. **Sobe 1:** a voz LiveKit real tem prova em aparelho (20/20), e o fix da queda veio com teste. H1 não passa de 6 porque o link da demo dá 404 e o e2e foi local. H2 fica em 7 pelo `.idea/` versionado, pelo `useTrip.ts` grande e pelos hooks sem teste |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto, sem commit novo desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Sobe 1. O diferencial do produto, a voz real, agora tem prova ponta a ponta em aparelho: 20 etapas por voz, da retirada à descarga, com a estadia de R$ 405,00 vinda do backend e vista no painel em modo API. O e2e achou 4 defeitos visíveis ao usuário, e todos foram corrigidos com teste. A demo pública está no ar (Vercel e CloudFront com banco, LLM e auth). Não chega a 8 por quatro motivos: o link do mobile dá 404, o e2e não rodou contra a demo pública, o recebedor do painel é simulado e o vídeo não existe |
| H2 | Implementação técnica | 6 | Sem mudança. O backend está no nível de referência (18/20). No mobile, a regra `agentParticipant` é um bom recorte com teste. Mas a CI do web está **confirmadamente vermelha** na `main`, e o fix de negação do backend abriu um falso negativo novo. O contrato API↔web e o recebedor continuam sem teste. Volta a 7 com o smoke corrigido e verde |
| H3 | Impacto | 7 | Sem mudança. A doca parada tem fonte brasileira: IER 2025 (5h09 de média e 11h40 em CD na Grande SP) e CNTA 2025 (91% não recebem a estadia). O benefício está estimado em R$ por entrega, e o OCOREN liga o produto ao TMS. Não sobe para 8 sem piloto ou usuário real |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Com um vídeo que explique a doca do zero, mostre a voz real no celular (o material do e2e serve) e feche com o valor em R$, a nota provável é 6-7 |
| | **Total** | **23/40** | Passa dos 20 por 3 pontos, **só se o vídeo existir**. Sem ele, o projeto é desclassificado (X7). Com o vídeo, a CI verde e o link do mobile corrigido, a nota provável é 27-28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11, e o keycloak em 26/11 |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | O script confirmou que os 4 são públicos e não são fork |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO** na demo | Os achados do script são falsos positivos: telefones `9000000xx` e e-mails `.test` no backend, `+5511999999999` como exemplo e CPF zerado em mockup no web, e números de path de SVG no keycloak. O risco é a ligação Twilio real disparada pela demo pública (ver *Alertas*) |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e o link do mobile dá 404 (S4) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmem no painel |
| X10 | Enquadramento | OK | Doca, estadia e fluxo de informação entre motorista, recebedor e CCO. O "modo direção" não pode ser vendido como segurança do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS** (eram 14).
- Os 4 RISCOS de X4 da rodada anterior sumiram, porque a API do GitHub respondeu.
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- O X6 aparece em backend, web e keycloak (3). Todos são falsos positivos.
- O keycloak não tem seção de dependências, link da demo nem a separação do que é de terceiros (3).
- O script deu OK no "link de demo HTTPS" do mobile, mas ele só confere o texto: o link dá 404.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Decidam se o keycloak entra. Recomendação: não submeter, ou completar o README dele antes |
| S4 | Demo HTTPS no ar | **RISCO.** O web (Vercel) e a API (CloudFront) estão no ar, mas o link do mobile dá 404. Ponham no painel `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

1. **Gravar o vídeo de 3 min e pôr o link no painel e nos 3 READMEs.**
   - Comecem pela doca em uma frase.
   - Mostrem a voz real no celular, aproveitando o roteiro e as capturas do e2e 20/20.
   - Mostrem o painel em modo API com o escalonamento.
   - Fechem com a estadia em R$ e o OCOREN.
   - Mostrem o recebedor real em `/recebedor?ligacao=<id>`, ou o simulado com o rótulo de simulação.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **CI do web verde.**
   - Em `tests-e2e/smoke.spec.ts:13`, esperem `/\/dashboard\/mobile-demo$/` e então naveguem para `/dashboard` antes de checar "Fila de alertas".
   - Confirmem o job verde no Actions.
   - Retorno: **H2 6→7 = +1**, e o último commit avaliado deixa de ter o X vermelho.
3. **Link do mobile vivo e voz real na demo pública.**
   - Ativem a Pages (Settings → Pages → GitHub Actions) ou troquem o link do README do mobile por `rodar-web-beta.vercel.app/mobile-web`.
   - Rodem uma vez o **Testar ao vivo (LiveKit)** contra o CloudFront com o `sha` novo, e registrem em `evidence/`.
   - Retorno: **S4 RISCO→OK; H1 7→8 = +1.**

## Observações

- O e2e no celular é a melhor prova do projeto até agora. Um script reproduzível, com voz sintética tocada no microfone real, achou 4 defeitos, e todos foram corrigidos com teste no mesmo dia. Para um júri de dados/ML, vale citar no vídeo e no README de entrada.
- O deploy do backend ainda não levou `73f69bd`. Confiram que o `/health` mostra o `sha` novo antes de gravar.
- Prioridades por data:
  - **29/11:** a última janela razoável para mudança de código (smoke do web, negação nos alertas e na fila, cache negativo da Routes API).
  - **30/11:** só o link do vídeo, os links e o `/health` com o último `sha`.
- Pendências do time, fora da nota:
  - rodar `/registrar rodar-mobile` (o STATUS dá a Pages como Ok);
  - rodar `/registrar rodar-web`;
  - registrar a troca Agora → LiveKit com `/adr`;
  - tirar o `.idea/` do mobile.
- `PLAN.md` continua com o *Demo path* e as fases como placeholders. Isso não pesa na rubrica, mas o roteiro do vídeo precisa existir em algum lugar.
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8). A demo precisa continuar no ar durante a avaliação.
