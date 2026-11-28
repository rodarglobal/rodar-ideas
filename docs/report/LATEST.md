# Judge: RODAR (projeto), 2026-11-28 12:35

Gatilho: push na main de rodar-mobile cd9f62e por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 8a91787, rodar-web 431969e, rodar-mobile cd9f62e, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 3 RISCOS (X7 sem vídeo, S4 com o link do mobile em 404, X6 com Twilio ligado na demo pública) · Prazo: faltam 2d11h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-1225](judge-20261128-1225.md), 23/40): a nota **sobe 1**, de 23 para 24, em H2. Os dois defeitos que seguravam H2 em 6 foram corrigidos. Entraram 6 commits:
- **web, 3 commits (`f7c559f` → `431969e`):**
  - `72ee3cd` corrige o smoke e2e. Ele agora espera `/dashboard/mobile-demo` depois do login e entra no painel pela aba "Monitoramento".
  - Conferi por leitura que o link existe com esse nome: `pt.json:27` e `Layout.tsx:53`. O `repos/rodar-web/STATUS.md` diz que o teste passou local.
  - **Não confirmei o job verde no Actions**, porque a API do GitHub respondeu com limite de taxa nesta rodada.
  - `4a8e976` põe "Demo mobile" como 1ª aba. `431969e` mexe só no README.
  - O `repos/rodar-web/score.md` é de `70a2414`, 3 commits atrás: conferi o repo eu mesmo.
- **backend, 2 commits (`73f69bd` → `8a91787`):**
  - `f62f053` restringe a negação dos alertas, o achado do score anterior.
  - Testei `classificar()` direto. "não posso seguir porque quebrou" volta a `problema`/`critico`, e o mesmo vale para "sem problema, mas o pneu furou" e "não tô com problema, mas a carreta tombou".
  - "sem avaria", "nenhum problema" e "não vou atrasar" continuam `info`. Sobra um falso positivo inofensivo: "sem pneu furado" vira `critico`.
  - O `score.md` é de `73f69bd`, 2 commits atrás. O commit novo fecha um alerta dele e não abre outro, então a nota 18/20 fica.
- **mobile, 1 commit (`cd9f62e`):** só o README (724 testes). O `score.md` foi refeito agora, nesse commit, e dá **13/20**. Aceito.

**Conferido às 12h36 (-03):**
- `https://d3fy4m7zwukr3x.cloudfront.net/health` responde 200 com **`sha: "8a91787"`**: o deploy está em dia com a HEAD do backend, e os fixes do LiveKit e da negação estão no ar. Seguem `twilio_configurado: true`, `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`.
- `rodar-web-beta.vercel.app/home` e `/mobile-web` responderam 200.
- `https://rodarglobal.github.io/rodar-mobile/` dá **404 (13ª rodada)**.
- Os 3 READMEs de código ainda têm o comentário-lembrete do vídeo: backend l.44, web l.39, mobile l.38.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe.** Nenhum README tem o link. Sem o vídeo, o projeto é desclassificado. Faltam 2d11h.
- **RISCO S4/H1: o link da demo do mobile dá 404 (13ª rodada).** O README do mobile (l.31 e l.261) aponta para uma Pages que não está ativada. O `repos/rodar-mobile/STATUS.md` l.51 agora registra a contradição, mas a l.112 ainda lista "demo pública no GitHub Pages" como entregue. Há duas saídas:
  - ativar a Pages (Settings → Pages → Source: GitHub Actions);
  - ou trocar o link por `rodar-web-beta.vercel.app/mobile-web`.
- **RISCO X6, precisa de humano: a demo pública pode fazer uma ligação telefônica real.**
  - Em produção, o Twilio está configurado e `ligar_recebedor_na_aproximacao` está `true`.
  - Se ninguém assumir a Task, o 3º nível do escalonamento disca.
  - Confirmem que o destino é um número do time, e não o fictício `+5519900000002`, que pode ser de alguém.
- **H2, a confirmar: a CI do web deve estar verde em `431969e`, mas isso não foi visto no Actions.** Abram o Actions e confirmem. Se continuar vermelha, H2 volta a 6.
- **RISCO H1, sem mudança:**
  - o e2e de voz real (20/20) rodou contra o backend local, não contra o CloudFront;
  - o recebedor do painel (`ReceiverCallPhone`) é uma transcrição montada no navegador.
- **Sem mudança:**
  - não há teste de contrato API↔web nem do `ReceiverCallPhone`;
  - `_FILA_NA_DOCA` (`app/dominio/ocorrencias.py:137`) não trata negação;
  - a 5e falha 1 em 4;
  - falta o cache negativo da Routes API (`FleetMap.tsx:123`). O STATUS do web mediu que o 403 não se repete por tick, e isso reduz o efeito;
  - a l.239 do README do web diz que o deploy "não chama uma API real", o que o `/mobile-web` com voz real desmente;
  - `.idea/` e `scripts/e2e/__pycache__/*.pyc` continuam versionados no mobile.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 8a91787 | 9 | 9 | **18** | `repos/rodar-backend/score.md` é de `73f69bd`. Conferi `f62f053`: fecha o falso negativo da negação, com 3 casos de teste novos. O deploy está em dia. Mantém |
| rodar-web | 431969e | 8 | 7 | **15** | Conferido pelo judge projeto, porque o `score.md` é de `70a2414`. **Sobe 1 (H2 6→7)** com o smoke corrigido. A ressalva é que o job verde não foi visto no Actions |
| rodar-mobile | cd9f62e | 6 | 7 | **13** | `repos/rodar-mobile/score.md` (12h33, mesmo commit) |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Não há commit novo desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Sem mudança. A voz real tem prova em aparelho: 20 etapas por voz, com a estadia de R$ 405,00 vinda do backend. A demo pública está no ar: Vercel 200 e CloudFront com banco, LLM e auth, já no `sha` da HEAD. Não chega a 8 porque o link do mobile dá 404, o e2e não rodou contra a demo pública, o recebedor do painel é simulado e o vídeo não existe |
| H2 | Implementação técnica | 7 | Sobe 1. Os dois motivos da queda foram corrigidos em menos de 10 minutos e com teste: o smoke do web e a negação larga demais no backend. O backend continua no nível de referência (18/20). Não sobe a 8 porque não há teste de contrato API↔web, o `ReceiverCallPhone` não tem teste, o `useTrip.ts` tem 1549 linhas e há `.idea/` e `.pyc` versionados |
| H3 | Impacto | 7 | Sem mudança. A dor tem fonte brasileira: IER 2025 (5h09 de espera média, 11h40 em CD na Grande SP) e CNTA 2025 (91% não recebem a estadia). O benefício está estimado em R$ por entrega, e o OCOREN liga o produto ao TMS. Sem piloto ou usuário real, não sobe |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Com um vídeo que explique a doca do zero, mostre a voz real no celular e feche com o valor em R$, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **mas só se o vídeo existir**. Sem ele, o projeto é desclassificado (X7). Com vídeo e link do mobile corrigido, a nota provável é 28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada no README do mobile |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | O script confirmou os 4 públicos e não fork. Manter até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO** na demo | Os achados do script são falsos positivos: `+55199000000xx`, `+5511900000001` e "Paula"/Atacado Campinas nos testes do backend; `+5511999999999` como exemplo E.164 e CPF zerado em mockup no web; coordenadas de SVG no keycloak. O risco real é a ligação PSTN pelo Twilio a partir da demo pública |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e o link do mobile dá 404 (S4) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4 pessoas. Confirmar no painel |
| X10 | Enquadramento | OK | Doca, estadia e fluxo de informação entre motorista, recebedor e CCO. O "modo direção" não pode ser vendido como segurança do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS** (iguais à rodada anterior).
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- X6 aparece em backend (telefones fictícios), web (exemplo E.164 e mockup) e keycloak (SVG). São 3 falsos positivos.
- O keycloak não tem seção de dependências, link da demo nem a separação do que é de terceiros (3).
- O script dá OK no link de demo do mobile porque só confere o texto. O link dá 404.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Recomendação: submeter backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **RISCO.** Web (Vercel) e API (CloudFront) estão no ar, mas o link do mobile dá 404. No painel, usem `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

1. **Gravar o vídeo de 3 min e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Comecem pela doca em uma frase, para um júri que nunca viu um caminhão parado.
   - Mostrem a voz real no celular, refazendo o roteiro do e2e 20/20 contra o CloudFront.
   - Mostrem o painel em modo API com o escalonamento.
   - Mostrem o recebedor real em `/recebedor?ligacao=<id>`, ou o simulado com o rótulo de simulação.
   - Fechem com a estadia em R$ e o OCOREN.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **Link do mobile vivo e voz real na demo pública.**
   - Ativem a Pages ou troquem o link do README do mobile por `rodar-web-beta.vercel.app/mobile-web`.
   - Rodem uma vez o "Testar ao vivo (LiveKit)" contra o CloudFront (`sha` 8a91787) e registrem em `evidence/`.
   - Retorno: **S4 RISCO→OK; H1 7→8 = +1.**
3. **Fechar o que o júri confere no código, em 29/11.**
   - Confirmem o job do web verde no Actions.
   - Ponham a mesma negação em `_FILA_NA_DOCA` e no ramo `complemento` (`tasks.py:283`).
   - Criem um teste de contrato com um fixture de `/cco/estado` e um teste do `ReceiverCallPhone`.
   - Tirem o `.idea/` e o `.pyc` do mobile.
   - Retorno: **protege H2 7** e abre caminho para H2 7→8 = +1.

## Observações

- O ciclo "judge acha → fix com teste → deploy" levou menos de 10 minutos nesta rodada, nos dois repos. Isso é ótimo para a nota. O cuidado agora é o congelamento: o último push precisa ser antes de 30/11 23h59, com a CI verde e o `/health` no `sha` final.
- O CloudFront já está no `sha` da HEAD do backend. Gravem o vídeo contra esse deploy, não contra o backend local.
- `PLAN.md` continua sem um *Demo path* concreto. Isso não pesa na rubrica, mas o roteiro do vídeo precisa existir em algum lugar antes de gravar.
- Pendências do time, fora da nota:
  - rodar `/registrar rodar-mobile` (o STATUS cita `55935a9`, 136 testes e a Pages como entregue);
  - registrar a troca Agora → LiveKit com `/adr`.
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8). A demo precisa continuar no ar durante a avaliação.
