# Judge: RODAR (projeto), 2026-11-29 21:06

Gatilho: push na main de rodar-backend 98774e6 por HenryFacens.
Repositórios avaliados: rodar-backend 98774e6, rodar-web 9355b22, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d2h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2040](judge-20261129-2040.md), 24/40): a nota **fica em 24**. Em 26 minutos entraram dois commits, um em cada ponta do mesmo protocolo:
- **backend `98774e6`** feat(voz): o agente confirma cada fala pedida por `rodar.control` com `{event: "spoken", id, ok, interrupted}` quando o áudio termina de tocar e anuncia o atributo `rodar.fala_confirmada`. Tem 4 testes novos. O `repos/rodar-backend/score.md` foi refeito às 21h04 sobre este commit e dá **16/20** (sem variação). Aceito, inclusive o alerta de regressão: o `speech_lock` agora fica preso durante todo o playout, e um `INTERRUPT` (resposta do CCO, mensagens, retorno da ligação) espera a fala anterior terminar.
- **web `9622db1` + merge `9355b22`** fix(tour): o score do web (`8f687f7`) é anterior à HEAD, então conferi este diff eu mesmo (5 arquivos, +96/−4). A etapa do tour só avança com a confirmação do agente, mais 400 ms de cauda de áudio, e tem uma rede de 120 s. Se o agente não anuncia o atributo, cai no indicador "falando", como antes. São 2 testes novos, só das funções puras (`agentConfirmsSpeech`, `spokenSpeechId`). `sayConfirmed` e a espera por estado não têm teste. A degradação é limpa. Estimativa do judge projeto: **15/20**, sem variação.
- **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 14 (estimativa do judge projeto; o `score.md` de 13/20 é de `cd9f62e`, com diferença só de README) e 10.

**Conferido às 21h06 (-03):**
- `/health` do CloudFront: `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "091fa5b"`**. A reserva de voz está no ar, mas `98774e6` ainda não. `recebedor_modo: "rtc"`.
- Vercel: `/home`, `/demo`, `/mobile-web` e `/dashboard/operator` respondem 200. O web provavelmente já publicou `9355b22`, **antes** do backend. Enquanto o backend não sobe, cada fala do tour espera até 2 s pelo atributo (`waitConfirmsSpeech`) antes de cair no modo antigo. Não quebra, mas o tour fica mais lento até o deploy do backend. Isso inverte a ordem combinada (backend, conferir `/health`, depois web).
- Os três READMEs de código ainda têm o comentário-lembrete do vídeo: backend l.44, web l.39, mobile l.38.
- Não abri tour nem ligação, porque gastam crédito pago.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam 26 horas.** Nenhum README tem o link, e o painel precisa dele. Os `tour.mp4` de 1 min não contam (o do mobile tem voz simulada). Sem o vídeo, o projeto é desclassificado. Ele também é o plano B do item 7.3, se a demo cair.
- **Os dois commits de hoje à noite mexem justamente no tour, que é a cena do vídeo.** Gravem o vídeo **depois** de o `/health` mostrar `98774e6` (ou o commit de correção) e de um tour completo conferido em aba anônima. Não gravem durante o deploy.
- **H1/H2, regressão nova no backend (do `score.md`):** com o `speech_lock` preso no playout, o `INTERRUPT` virou na prática um `APPEND`. A resposta do CCO ao motorista (`chamados.py:213`), as mensagens (`mensagens.py:71`) e o retorno da ligação (`ligacoes.py:246`) podem chegar atrasados atrás de um aviso longo. Isso atinge o produto, não só o tour. Nenhum teste cobre o caso. É uma correção de uma linha e um teste: chamem `session.interrupt` antes do `async with`.
- **RISCO H1 (já aconteceu uma vez): a causa do esgotamento de crédito continua aberta.** O IP vem de `X-Forwarded-For[0]`, não há teto global no `/demo/tour` nem no `/demo/sessao`, e o limitador é em memória. A reserva usa a mesma `LLM_API_KEY` do texto, então o próximo abuso derruba voz e texto juntos, durante 12 dias sem poder fazer commit.
- **RISCO X6 alto, em produção, sem mudança.** `/demo/ligar` liga para qualquer celular brasileiro, com um token de `/auth/sso` que não pede senha. A fala de quem atende (`FALA_RECEBEDOR`) fica em leitura aberta. A voz do visitante vai à OpenAI pela reserva, e isso não está declarado.
- **H1: nenhum tour nem ligação real provados contra a AWS em `evidence/`.** O último registro com `sha` é de 28/11 (`8b303db`). No fluxo do produto (`rtc`), a ligação ao recebedor termina `nao_atendida`.
- **Declarações contraditórias, quinto relatório seguido.** Web l.313 ("sem SIP ou chamada telefônica") e l.184 e 281 ("Agora RTC"). O backend não tem a OpenAI Realtime nem o Twilio SIP em "Serviços externos", e a l.475 diz que a voz "não depende dessa chave". O README do web diz "154 no web", mas o último score do web contou 163 testes.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` cobre `091fa5b`, mas não `98774e6`. O `repos/rodar-web/STATUS.md` para em `8f687f7` e não cita `9622db1`. O `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 98774e6 | 8 | 8 | **16** | `repos/rodar-backend/score.md` (29/11 21h04, mesmo commit). Regressão de `INTERRUPT` sem teste, e `98774e6` ainda não está no ar |
| rodar-web | 9355b22 | 8 | 7 | **15** | Estimativa do judge projeto. O `score.md` é de `8f687f7` (00h24), e conferi o diff até `9355b22`: protocolo limpo, mas 2 testes só das funções puras |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, com diferença só de README |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Web e API estão no ar (`/health` todo `true`, reserva de voz em produção), `/demo` entra sem login, e a voz real tem prova em aparelho (e2e 20/20). A confirmação de fala deixa o tour sincronizado com a tela, e a cena do vídeo melhora. Não sobe a 8: não há tour nem ligação real com `sha` em `evidence/`, `98774e6` ainda não está no ar, a causa do esgotamento segue aberta, e agora a resposta do CCO pode atrasar atrás de um aviso. Se o júri pegar a voz muda de novo, cai para 5-6 |
| H2 | Implementação técnica | 7 | Mantém. O protocolo `speak`/`spoken` é bem desenhado nos dois lados: id validado, resposta só a quem pediu, `ok=false` em falha, anúncio por atributo, compatibilidade com agente antigo, rede de 120 s e 6 testes novos no total. Mas entrou uma regressão de concorrência sem teste, o lado web só testa as funções puras, as versões do LiveKit não estão fixas, o código depende de um módulo privado do SDK, e continuam os defeitos de desenho da Demo (IP confiado ao cliente, limitador em memória, nenhum teto global, transcrição aberta, nenhum teste de contrato web↔backend) |
| H3 | Impacto | 7 | Mantém. A home tem os números com fonte linkada (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT, STF), a estadia em R$ por entrega e o OCOREN para o TMS. Não vai a 8 porque o benefício é estimado, sem transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home já tem a frase de abertura e a prova (Fontes), e o tour por voz agora fica em sincronia com a tela, o que é bom para gravar. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com o vídeo, a voz conferida no ar com o `sha` final e um teto global de sessões, a nota provável é 27-28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais do script são fictícios (`+55119000000xx`, `+55199000000xx`, `.test`, `+5511999999999`, CPF zerado, falso positivo no `rodar-logo.svg`). O risco é de comportamento: `/demo/ligar` disca para terceiros, a fala fica em leitura aberta e o áudio vai à OpenAI sem declaração. Troquem `(31) 99157-0000` em `test_demo.py` |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo motorista → recebedor → CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos do relatório anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- Possíveis telefones no backend (`.env.example`, `settings.py`, `seed.py`, `demo.py`), no web (`dispatch.ts` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). Todos são placeholders ou falso positivo (3).
- O keycloak não tem seção de dependências, link da demo HTTPS nem a separação do que é de terceiros (3).
- Deram OK: X1, X3 e X4 nos quatro, nenhum `.env` nem credencial versionados, a main em dia e o README completo em backend, web e mobile.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK, com ressalva.** Vercel e CloudFront respondem (200, `/health` todo `true`). A voz não foi conferida nesta rodada, e o backend está um commit atrás do web. No painel, usem `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam 26 horas. A prioridade é o que evita a desclassificação e o que protege H1.

1. **Gravar o vídeo de 3 min amanhã e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Abram com a frase da home e um segundo da seção Fontes.
   - Depois, `/demo` sem login e o tour por voz (agora em sincronia), com o celular de alguém do time tocando na ligação ao "recebedor". Mostrem o escalonamento em `/dashboard/operator` e fechem com a estadia em R$ e o OCOREN.
   - Gravem só depois de o `/health` mostrar o `sha` final. Se a voz em produção falhar, gravem a voz real no Galaxy A15 e digam isso no vídeo.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que mantém o projeto na disputa.
2. **Um último commit de correção no backend, sem nada novo, e a prova no ar.**
   - `INTERRUPT` fora do `speech_lock`, com 1 teste de "INTERRUPT durante fala em andamento".
   - `_ip()` pelo `CloudFront-Viewer-Address` ou pelo último `X-Forwarded-For`.
   - Teto global de sessões simultâneas no `/demo/tour` e no `/demo/sessao` (por exemplo, 5).
   - Versões fixas (`==`) em `livekit-agents` e `livekit-plugins-openai`.
   - Nada de `FALA_RECEBEDOR` da Demo em leitura aberta.
   - Alarme de gasto na OpenAI e no LiveKit, hoje (é configuração).
   - Depois do deploy, um tour completo em aba anônima, com o `sha`, o modelo que atendeu e se os `spoken` chegaram registrados em `evidence/`.
   - Retorno: **H1 7→8 = +1** com a prova no ar (e evita 7→5 se a voz ficar muda); **H2 7→8 = +1**; **X6 RISCO→OK.**
3. **Corrigir as declarações que o júri lê, no mesmo commit do item 2 e num do web.**
   - Backend: OpenAI Realtime e Twilio SIP em "Serviços externos", a l.475, e `/demo/*` e o trunk SIP em "Simulado / pré-existente".
   - Web: l.184 e 281 (LiveKit), l.313 (a ligação real existe) e o total de testes.
   - Se o trunk não for blindado, deixem-no vazio em produção (503) e escondam o cartão de ligação.
   - Retorno: o "o que é simulado" deixa de se contradizer. Sem ponto novo direto, mas tira o motivo para descontar em H2 e H4.

## Observações

- Os dois commits desta noite são melhorias de UX do tour, razoáveis no D-1, mas um deles trouxe uma regressão. Daqui até 30/11 23h59, cada commit precisa de um teste do caminho que ele toca **e** do caminho vizinho. Depois do commit de correção, congelem `/home`, `/demo`, `MobileWebDemoPage` e o `voice_agent`.
- Ordem de deploy: o web foi publicado antes do backend. Funcionou por causa da compatibilidade, mas mantenham a ordem: backend, conferir o `/health`, depois web.
- Exponham no `/health` qual modelo de voz está ativo e se o trunk SIP está configurado. É a forma mais barata de saber, durante a avaliação, se o júri está ouvindo a voz.
- Documentem no `infra/README.md` como desligar o tour e o `/ligar`, trocar o modelo e esvaziar `LIVEKIT_RESERVA_MODELO` só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- `PLAN.md` continua com fases-modelo e sem um *Demo path* concreto. O roteiro do item 1 pode servir de *Demo path*.
- Pendências do time, fora da nota: `/registrar` nos três repos e o `/adr` da troca Agora → LiveKit (o `CLAUDE.md` ainda cita a Agora como stack de voz).
