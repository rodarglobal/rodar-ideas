# Judge: RODAR (projeto), 2026-11-29 22:49

Gatilho: push na main de rodar-web 033c898 por HenryFacens.
Repositórios avaliados: rodar-backend ba5c80f, rodar-web 033c898, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d1h (cerca de 25h) para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2232](judge-20261129-2232.md), 24/40): a nota **continua em 24**. Só o web mudou, e a produção do backend alcançou a main.
- **web `3c494bb` → `033c898`** (`e1a39f7`, `b73fb91`, `ae94839` e o merge). O `repos/rodar-web/score.md` foi refeito às 22h46 sobre este mesmo commit e dá **16/20**, subindo de 15 (H2 7→8). Aceito. Destaques:
  - `e1a39f7` corrige um **bug que estava em produção**: com `VITE_API_BASE_URL` terminando em `/`, o tour abria `//cco/stream`, recebia 404 e ficava parado até o teto de 210 s depois da ligação. Agora a URL vem de `demoStreamUrl()`, que tem teste;
  - `b73fb91`: o cartão "Receba a ligação do agente" some quando `/demo/ligar` devolve 503. O README passa a falar em LiveKit e explica a ligação real em "O que é simulado". **Fecha a contradição do web (l.184, 281 e 313)**, que vinha de sete relatórios;
  - `ae94839`: cache negativo da Routes API e três testes de contrato de `/cco/estado`. Fecha o alerta "sem teste de contrato web↔backend" no lado do web;
  - 171/171 testes, typecheck, lint e build passam (conferido pelo judge do repo).
- **backend `ba5c80f`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 16 (score.md no mesmo commit), 14 e 10 (estimativas do judge projeto).

**Conferido às 22h50 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, agora com **`sha: "ba5c80f"`**: **a produção do backend está na main**. `recebedor_modo` continua `"rtc"` e `ligar_recebedor_na_aproximacao` continua `true`.
- Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200. Segundo o score do web, o bundle publicado já contém `demoStreamUrl`, o tratamento do 503 e o `+55` fixo.
- `twilio_configurado: true`, então o cartão da ligação real **continua visível** em produção e `/demo/ligar` continua discando. O `b73fb91` só esconde o cartão quando o trunk está vazio.
- `receiverCallRecap` (web `model.ts:85`) continua repetindo a transcrição inteira, sem conferir se houve doca ou previsão. O falso positivo do backend ("Alô? Quem fala? Tchau" vira `respondida`) segue sendo falado em voz alta no tour.
- `evidence/` continua sem tour nem ligação real registrados com `sha` (último arquivo de 26/11).
- Não abri tour, não fiz ligação e não chamei `/v1/voice/encerrar`, porque gastam crédito, discam para telefone real ou derrubam uma ligação em andamento.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 25 horas.** Nenhum README tem o link (backend l.44, web l.39 e mobile l.38 continuam com o comentário-lembrete), e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, o projeto é desclassificado, e pelo item 7.3 ele também é o plano B se a demo cair.
- **Pela primeira vez no D-1, web e backend estão no ar com a HEAD da main.** É a janela para gravar. Cada push a partir daqui muda o que o vídeo mostra. A correção do stream (`e1a39f7`) nunca foi conferida com uma ligação real na URL pública: esse é o primeiro teste antes de gravar.
- **H1, sem mudança: falso positivo de "respondida".** `_fechar` (backend) registra a resposta pela transcrição sempre que alguém falou, sem exigir doca, previsão ou `nao_recebe`. Com a despedida automática, "Alô? Quem fala? Tchau" encerra a ligação e vira `respondida`, e o tour do web repete a frase. O `ligacao_nao_atendida`, que é a prova para a estadia e o gatilho do escalonamento ao CCO, deixa de sair. A correção é de 3 linhas no backend, mais 1 teste.
- **H2, sem mudança: `/v1/voice/encerrar`, `/turn` e `/tool` sem autenticação.** Sem o header `X-Avisai-Sessao`, o encerrar pega a sessão ativa mais recente. O `INTERRUPT` continua dentro do `speech_lock`, sem teste, e `livekit-agents`/`livekit-plugins-openai` continuam sem versão fixa.
- **RISCO de custo e de H1 na avaliação, sem mudança:** não há teto global no `/demo/tour` nem no `/demo/sessao`, o IP vem de `X-Forwarded-For[0]`, o limitador fica em memória e a reserva usa a mesma `LLM_API_KEY`. O crédito já se esgotou uma vez. Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. O `FALA_RECEBEDOR` fica em leitura aberta, e a voz do visitante vai à OpenAI pela reserva sem estar declarada. O web agora sabe esconder o cartão; basta esvaziar o trunk em produção (503) para fechar o risco sem commit.
- **Declarações, metade resolvida:** o web está coerente desde `b73fb91`. O backend continua com a reserva nas l.78 e 475, OpenAI Realtime/GPT-Live fora de "Serviços externos" (l.76 e 512) e o trunk SIP e `/demo/*` fora de "Simulado".
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para em `3c494bb` (faltam `e1a39f7`, `b73fb91`, `ae94839`; l.75 diz 146 testes, hoje são 171). `repos/rodar-backend/STATUS.md` não traz `88c1760` (despedida). `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | ba5c80f | 8 | 8 | **16** | `repos/rodar-backend/score.md` (29/11 22h30, mesmo commit da HEAD). Agora no ar (`/health` com `ba5c80f`). Fallback com "alô", endpoint anônimo e SDK sem versão continuam |
| rodar-web | 033c898 | 8 | 8 | **16** | `repos/rodar-web/score.md` (29/11 22h46, mesmo commit da HEAD). Subiu de 15: bug do stream em produção corrigido, cartão some no 503, contrato `/cco/estado` testado, README coerente |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto (o `score.md` de 13/20 é de `cd9f62e`, com diferença só de README). Sem commit novo |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém, mais perto do 8. Web e API estão no ar **com a HEAD das duas mains** (`/health` todo `true`, `sha: ba5c80f`), `/demo` entra sem login, a voz real tem prova em aparelho (e2e 20/20 do mobile), e o web tirou duas formas de a demo travar na mão do júri (stream com barra dupla, cartão sem trunk). Não sobe a 8: nada em `evidence/` com `sha`, o tour com ligação real na URL pública não foi conferido depois de `e1a39f7`, o fallback transforma "alô, tchau" em resposta e o AvisAI fala isso, e a causa do esgotamento de crédito continua aberta. Se o júri pegar a voz muda, cai para 5-6 |
| H2 | Implementação técnica | 7 | Mantém. A favor: contrato `/cco/estado` testado do lado do web, cache negativo da Routes API, `useSyncExternalStore` para a disponibilidade da ligação, a regex ancorada da despedida, `_fechar` reaproveitado, encerramento idempotente e saída segura testada com backend em 503. Contra: endpoints de voz anônimos que mudam estado, o lock do `INTERRUPT` sem teste, o SDK sem versão fixa com `except: pass`, IP confiado ao cliente e limitador em memória, e `MobileWebDemoPage.tsx` com 1.230 linhas. Um backend com os três primeiros resolvidos levaria a 8 |
| H3 | Impacto | 7 | Mantém. A home tem os números com fonte linkada (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT, STF), a estadia em R$ por entrega e o OCOREN para o TMS. Não vai a 8: o benefício é estimado, sem transportadora, recebedor ou piloto. O falso positivo enfraquece a promessa de "prova para a estadia" se o júri cair nele |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura e as fontes, e o tour termina com o resumo falado e a ligação caindo na despedida, que é um bom fecho. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com o vídeo, um tour real no ar registrado e o fallback corrigido, a nota provável é 27-28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais do script são fictícios (`+55119000000xx`, `+55199000000xx`, `.test`, `+5511999999999` em texto de validação, CPF zerado no html de `docs/RODAR-telas`, falso positivo no `rodar-logo.svg`). O risco vem do comportamento: `/demo/ligar` disca para terceiros, a fala fica em leitura aberta e o áudio vai à OpenAI sem declaração |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo motorista → recebedor → CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos da rodada anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts:62,216,292,446` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`): todos placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem separação do que é de terceiros (3 RISCOS).
- OK: X1, X3 e X4 nos quatro, nenhum `.env` nem credencial versionados, main em dia com o remote, README completo em backend, web e mobile.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK.** Vercel e CloudFront respondem (200, `/health` todo `true`), e as duas produções estão na HEAD da main (`ba5c80f`, `033c898`). A voz não foi conferida nesta rodada. No painel, usem `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 25 horas. Nesta ordem, só o que evita a desclassificação e sobe H1 e H3:

1. **Vídeo de até 3 min, gravado agora sobre o que está no ar (`ba5c80f` + `033c898`), com o link no painel e nas l.44/39/38 dos READMEs.**
   - Antes: 2 ou 3 tours completos com ligação real em `rodar-web-beta.vercel.app/demo`, em aba anônima, para confirmar que o tour segue depois da ligação (`e1a39f7`).
   - Roteiro: uma frase sobre o caminhão parado na doca, 1 segundo da fonte, o tour com a ligação tocando no celular, o recebedor dizendo a doca, o AvisAI repetindo e a ligação caindo no "até mais", e fecho na estadia em R$.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota é zero.
2. **Um último commit só de correção no backend, até a tarde de 30/11, e depois um tour real registrado em `evidence/` com o `sha`.**
   - `_fechar` só registra `respondida` com doca, previsão ou `nao_recebe` (1 teste com "alô, tchau").
   - Segredo compartilhado em `/v1/voice/*`, sem o fallback para "a sessão mais recente".
   - `livekit-agents` e `livekit-plugins-openai` fixos com `==`, e o `INTERRUPT` fora do `speech_lock` (1 teste).
   - Ganho: **H1 7→8 = +1** e **H2 7→8 = +1**. Se o vídeo já estiver gravado, regravem só a cena da ligação, ou deixem esse commit de fora: o item 1 vale mais.
3. **Fechar o X6 sem commit: esvaziar o trunk SIP em produção (o backend devolve 503 e o web, desde `b73fb91`, esconde o cartão), ou exigir login real em `/demo/ligar`; e corrigir as declarações do backend** (OpenAI Realtime/GPT-Live e Twilio SIP em serviços externos, l.78 e 475, `/demo/*` em simulado).
   - Ganho: **X6 RISCO→OK**, e protege o H2 de um júri que compare o README com o código. Atenção: sem trunk, o vídeo precisa ter sido gravado antes, porque a cena da ligação real some da demo.

## Observações

- O ciclo do web foi o certo: menos funcionalidade, mais "não quebra na mão do júri". O backend precisa do mesmo: depois do item 2, parar.
- Pela primeira vez no D-1 a produção bate com as duas mains. Gravem nesta janela, antes de qualquer push novo.
- Exponham no `/health` qual modelo de voz está ativo e confirmem que a chave OpenAI de produção tem saldo e acesso ao modelo usado.
- Documentem no `infra/README.md` como desligar o tour, a ligação e a reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar` em web, backend e mobile: os três STATUS estão atrás da HEAD.
