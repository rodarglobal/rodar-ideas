# Judge: RODAR (projeto), 2026-11-28 13:12

Gatilho: push na main de rodar-backend 66e13fb por HenryFacens.
Repositórios avaliados: rodar-backend 66e13fb, rodar-web e284908, rodar-mobile 7cc5f45, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo, X6 com Twilio ligado na demo pública) · Prazo: faltam 2d10h47 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-1235](judge-20261128-1235.md), 24/40): a nota **fica em 24**. Um risco de submissão foi fechado (o link do mobile), e um defeito de H1 que já existia passou a pesar (o recebedor nunca atende em produção). Entraram 3 commits:
- **mobile `7cc5f45`:** o README (l.31 e l.261) troca o link `rodarglobal.github.io/rodar-mobile` (404) por `rodar-web-beta.vercel.app/mobile-web`.
  - Conferi às 13h12: o link novo responde **200**, e a Pages antiga segue em 404, mas agora ninguém aponta para ela.
  - O texto deixa claro que a demo no ar é publicada pelo rodar-web. Fecha o RISCO S4 da 13ª rodada.
  - O `repos/rodar-mobile/score.md` é de `cd9f62e`, 1 commit atrás. Conferi o diff eu mesmo: **H1 6→7, 14/20**.
- **web `e284908`:** a página do operador (`/dashboard/operator`) volta a atender o fallback RTC, agora pelo LiveKit.
  - Desde a troca Agora → LiveKit, o backend mandava `livekit_tocando` e `url/room/identity/token`. O painel esperava `agora_tocando` e `app_id/channel/uid`, então **rejeitava a chamada no modo API e o operador nunca atendia**. Nenhuma rodada anterior do judge viu isso.
  - Conferi no backend (`app/api/compat.py:134`, `app/api/agentes.py:43`, `models.py`): o contrato novo do web casa com o que o backend envia.
  - O commit tira o `agora-rtc-sdk-ng` (542 linhas a menos no lock) e trata o microfone bloqueado: o operador ainda ouve o agente.
  - Rodei aqui depois de `npm ci`: `typecheck` sem erros e **146/146 testes**. O fixture de `tests/api-client.test.mjs` foi atualizado à mão, e não há teste novo da `OperatorPage`.
  - O `repos/rodar-web/score.md` é de `70a2414`, 4 commits atrás. Conferi eu mesmo e a nota fica em **15/20**.
- **backend `66e13fb`:** o 201 do Twilio deixa de contar como ligação feita. O `repos/rodar-backend/score.md` foi refeito agora nesse commit e dá **17/20** (-1). Aceito. A queda vem do recebedor: em `recebedor_modo=rtc`, o link da sala não é entregue a ninguém, e toda ligação ao recebedor termina `nao_atendida`.

**Conferido às 13h12 (-03):**
- O `/health` do CloudFront responde `ok`, com banco, LLM, LiveKit e auth, mas com **`sha: "8a91787"`**. O deploy de `66e13fb` ainda não chegou.
- Seguem `twilio_configurado: true`, `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`.
- Vercel: `/home`, `/login`, `/mobile-web` e `/dashboard/operator` responderam 200.
- Os 3 READMEs de código ainda têm o comentário-lembrete do vídeo: backend l.44, web l.39, mobile l.38.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe.** Nenhum README tem o link. Sem o vídeo, o projeto é desclassificado. Faltam 2d10h.
- **RISCO X6, precisa de humano: a demo pública pode fazer uma ligação telefônica real.**
  - Com `66e13fb`, o 3º nível disca de verdade pelo Twilio, e o commit diz que o destino é o celular do operador do time.
  - Confirmem que nenhum fluxo da demo pública disca para `+5519900000002` ou para outro número que possa pertencer a um terceiro.
- **H1: o recebedor nunca atende na demo pública** (achado do `score.md` do backend, registrado pelo próprio time no `repos/rodar-backend/STATUS.md`).
  - Em modo `rtc`, a ligação é uma sala LiveKit com um link (`pagina_recebedor`), mas nem SMS nem o painel entregam esse link.
  - Para o júri, isso aparece como "ligou para o recebedor e ninguém atendeu" em toda chegada. "Avisa o recebedor" é a primeira frase do pitch.
  - O `ReceiverCallPhone` do web é uma transcrição montada no navegador e não substitui isso. No vídeo, ele precisa aparecer com o rótulo de simulação.
- **H2: o bug do operador (`e284908`) é a prova de que falta o teste de contrato API↔web.**
  - Os fixtures do web são escritos à mão e continuaram "verdes" com um contrato velho por várias horas.
  - Um fixture gerado a partir do backend (ou um teste de `/cco/estado` e `/ligacoes/operador`) teria pegado o erro.
- **H2: há dois escalonamentos em paralelo para a mesma chegada no backend** (`tasks.loop_escalonamento` e `chamados.monitorar`). O segundo fecha em `chamado_cco_timeout`, e a linha do tempo dá a impressão de que o sistema desistiu.
- **Deploy atrasado:** o `/health` está em `8a91787`, não em `66e13fb`. Confiram o deploy antes de gravar o vídeo.
- **Sem mudança:**
  - `_FILA_NA_DOCA` e o ramo `complemento` (`tasks.py:283`) não tratam negação;
  - a 5e falha 1 em 4;
  - o e2e de voz real (20/20) rodou contra o backend local, não contra o CloudFront;
  - `.idea/` e `scripts/e2e/__pycache__/*.pyc` continuam versionados no mobile;
  - o job verde da CI do web não foi visto no Actions (a API do GitHub não respondeu de novo).
- **STATUS desatualizado (dos 3 repos):**
  - `repos/rodar-backend/STATUS.md` para em `73f69bd`;
  - `repos/rodar-web/STATUS.md` para em `4a8e976` e não cita `e284908`;
  - `repos/rodar-mobile/STATUS.md` para em `55935a9`.

  Rodar `/registrar` nos três.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 66e13fb | 8 | 9 | **17** | `repos/rodar-backend/score.md` (13h10, mesmo commit). Cai 1 porque o recebedor nunca atende em produção |
| rodar-web | e284908 | 8 | 7 | **15** | Conferido pelo judge projeto (o `score.md` é de `70a2414`). O fallback do operador volta a funcionar no modo API, mas sem teste novo. Mantém |
| rodar-mobile | 7cc5f45 | 7 | 7 | **14** | Conferido pelo judge projeto (o `score.md` é de `cd9f62e`). **Sobe 1 (H1 6→7)** porque o link da demo deixou de dar 404 |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Não há commit novo desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Sem mudança. Os dois links da demo agora abrem: Vercel 200 e CloudFront com banco, LLM e auth. A voz real tem prova em aparelho (20 etapas por voz, com a estadia de R$ 405,00 vinda do backend). O fallback do operador volta a ser atendível. Não chega a 8 porque o recebedor, o primeiro ator do pitch, nunca atende na demo pública, o e2e não rodou contra o CloudFront, o deploy está um commit atrás e o vídeo não existe |
| H2 | Implementação técnica | 7 | Sem mudança. O backend continua no nível de referência (H2 9): fixes pequenos, com teste e com um `FakeTwilio` que simula a sequência de status. Não sobe a 8 por quatro motivos: o contrato API↔web quebrou sem nenhum teste perceber, há dois escalonamentos paralelos para a mesma chegada, o `ReceiverCallPhone` e a `OperatorPage` não têm teste e há `.idea/` e `.pyc` versionados |
| H3 | Impacto | 7 | Sem mudança. A dor tem fonte brasileira: IER 2025 (5h09 de espera média, 11h40 em CD na Grande SP) e CNTA 2025 (91% não recebem a estadia). O benefício está estimado em R$ por entrega, e o OCOREN liga o produto ao TMS. Sem piloto ou usuário real, não sobe |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Com um vídeo que explique a doca do zero, mostre a voz real no celular e feche com o valor em R$, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **mas só se o vídeo existir**. Sem ele, o projeto é desclassificado (X7). Com o vídeo e o recebedor atendendo de verdade, a nota provável é 28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada no README do mobile |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK, precisa de humano | O script não conseguiu consultar a API do GitHub (limite ou rede), daí os 4 RISCOS novos. As rodadas anteriores confirmaram que os 4 são públicos e não fork, e as demos respondem. Manter públicos até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO** na demo | Os achados do script são falsos positivos: `+55199000000xx` e `+5511900000001` com e-mail `.test` no backend, `+5511999999999` como exemplo E.164 e CPF zerado em mockup no web, coordenadas de SVG no keycloak. O risco real é a ligação PSTN pelo Twilio a partir da demo pública |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4 pessoas. Confirmar no painel |
| X10 | Enquadramento | OK | Doca, estadia e fluxo de informação entre motorista, recebedor e CCO. O "modo direção" não pode ser vendido como segurança do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 14 RISCOS**.
- X4 em todos os 4 repos, porque a API do GitHub não foi consultada (4).
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- X6 em backend (telefones fictícios), web (exemplo E.164 e mockup) e keycloak (SVG). São 3 falsos positivos.
- O keycloak não tem seção de dependências, link da demo nem a separação do que é de terceiros (3).
- X1, X3 e X7/X8 (main em dia com o remote) estão OK nos quatro.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Recomendação: submeter backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK.** Web (Vercel) e API (CloudFront) estão no ar, e o link do mobile agora abre. No painel, usem `rodar-web-beta.vercel.app/home`. Mantenham no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

1. **Gravar o vídeo de 3 min e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Comecem pela doca em uma frase, para um júri que nunca viu um caminhão parado.
   - Mostrem a voz real no celular contra o CloudFront, já no `sha` final.
   - Mostrem o painel em modo API com o escalonamento e o operador atendendo pelo `/dashboard/operator`, que agora funciona.
   - Mostrem o recebedor atendendo de verdade (item 2), ou o simulado com o rótulo de simulação, sem dizer que é real.
   - Fechem com a estadia em R$ e o OCOREN.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **Fazer o recebedor atender na demo pública, em 29/11.**
   - O mínimo é o `/cco/estado` expor `pagina_recebedor` e o painel ganhar um botão "Abrir recebedor", como o do operador.
   - A alternativa é mandar o link por SMS pelo Twilio, que já está ligado, para um número do time.
   - Junto, façam o `chamados.monitorar` só registrar na chegada, para que não exista uma segunda linha do tempo que "desiste".
   - Depois, rodem uma vez contra a AWS e registrem em `evidence/`, com o `sha`.
   - Retorno: **H1 7→8 = +1**, e protege o H3: o vídeo pode dizer "avisamos o recebedor" com prova.
3. **Fechar o que o júri técnico confere no código, em 29/11.**
   - Um teste de contrato web↔backend com fixtures tirados das respostas reais de `/cco/estado` e `/ligacoes/operador`. É o buraco que deixou o operador quebrado.
   - A negação em `_FILA_NA_DOCA` e no ramo `complemento`.
   - O fallback no fim de `acompanhar_twilio` para os casos de `ringing` eterno ou status `None`.
   - Tirar o `.idea/` e o `.pyc` do mobile.
   - Confirmar o job do web verde no Actions e o `/health` no `sha` da HEAD.
   - Retorno: **H2 7→8 = +1.**

## Observações

- O ciclo "judge acha → fix com teste → deploy" segue rápido. O link do mobile, que ficou 13 rodadas em 404, foi corrigido em 2 linhas. O cuidado agora é o congelamento: o último push precisa ser antes de 30/11 23h59, com a CI verde e o `/health` no `sha` final.
- O bug do operador ficou invisível porque nenhuma rodada (nem do judge) exercitou o fallback RTC no modo API. Antes de gravar, façam uma passada completa do roteiro do vídeo contra a demo pública, não contra o local.
- `PLAN.md` continua sem um *Demo path* concreto, e as fases estão em placeholder. Isso não pesa na rubrica, mas o roteiro do vídeo precisa existir em algum lugar antes de gravar.
- Pendências do time, fora da nota:
  - rodar `/registrar` nos três repos;
  - registrar a troca Agora → LiveKit com `/adr`. O `e284908` acabou de tirar o último SDK da Agora do web, e o `CLAUDE.md` ainda cita a Agora como stack de voz.
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8). A demo precisa continuar no ar durante a avaliação.
