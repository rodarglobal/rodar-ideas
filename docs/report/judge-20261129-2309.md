# Judge: RODAR (projeto), 2026-11-29 23:09

Gatilho: push na main de rodar-backend 9e38349 por HenryFacens.
Repositórios avaliados: rodar-backend 9e38349, rodar-web 033c898, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d0h (cerca de 24h50) para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2249](judge-20261129-2249.md), 24/40): a nota **sobe 1, para 25** (H2 7→8). Só o backend mudou.
- **backend `ba5c80f` → `9e38349`** (`14b26c6` e o merge; 11 arquivos, +152/-40). O `repos/rodar-backend/score.md` foi refeito às 23h10 sobre este mesmo commit e dá **17/20** (H2 8→9). Aceito. Conferi no código os quatro pontos que o relatório anterior pedia no item 2 do *Maior retorno*:
  - `_fechar` só registra `respondida` com doca, previsão ou recusa; "alô, tchau" vira `nao_atendida` e sai `ligacao_nao_atendida`. Teste: `test_alo_tchau_nao_vira_resposta_do_recebedor` (`tests/api/test_llm.py:349`);
  - `/v1/voice/*` exigem `x-avisai-voz`, um HMAC por sessão comparado com `hmac.compare_digest` (`infra/auth.py:45`), e o fallback "sessão ativa mais recente" saiu;
  - `INTERRUPT` roda fora do `speech_lock`, com teste;
  - `livekit-agents==1.9.0` e `livekit-plugins-openai==1.9.0` fixados.
- **web `033c898`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 16 (score.md no mesmo commit), 14 e 10 (estimativas do judge projeto).

**Conferido às 23h10 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, mas **ainda com `sha: "ba5c80f"`**. O `9e38349` (commit das 23h07) ainda está em deploy. **A produção voltou a ficar atrás da main.**
- Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200.
- `evidence/` continua sem tour nem ligação real com `sha`.
- Não abri tour, não fiz ligação e não rodei a suíte: gastam crédito, discam para telefone real, e esta CI não tem Postgres.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 24h50.** Nenhum README tem o link (backend l.44, web l.39, mobile l.38 continuam com o comentário-lembrete), e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, o projeto é desclassificado. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1, nova e a maior ameaça técnica: o gateway de voz assinado é tudo ou nada, e ainda não foi provado no ar.** Se api e voice-agent não lerem o **mesmo** `AUTH_SEGREDO`, cada processo gera um segredo temporário, **toda** chamada do worker volta 401 e o agente entra mudo, sem contexto e sem ferramentas. Durante o rolling deploy, um worker antigo também recebe 401. Esperem o `/health` mostrar `9e38349` e façam **uma** sessão de voz com uma ferramenta chamada antes de gravar qualquer coisa. Até lá, a cena principal do vídeo está em risco.
- **A janela "produção = main" que o relatório anterior apontou foi fechada por este push.** Isso não é erro: o commit era o pedido. Mas qualquer vídeo gravado antes do deploy terminar mostra `ba5c80f`, com o falso positivo do "alô, tchau". Gravem depois da prova acima.
- **RISCO de custo e de H1 na avaliação, sem mudança:** não há teto global no `/demo/tour` nem no `/demo/sessao`, o IP vem de `X-Forwarded-For[0]`, o limitador fica em memória e a reserva usa a mesma `LLM_API_KEY`. O crédito já se esgotou uma vez. Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. A voz do visitante vai à OpenAI pela reserva sem estar declarada. Esvaziar o trunk em produção (503, e o web esconde o cartão) fecha o risco sem commit, mas só depois de gravar.
- **Declarações do backend, sem mudança:** a l.79 diz que a voz passa só pelo LiveKit Inference, a l.131 fala em "Gemini Live", mas a reserva vai à OpenAI (GPT-Live). "Serviços externos" (l.76) não cita a OpenAI Realtime/GPT-Live, e o trunk SIP e `/demo/*` estão fora de "Simulado". O README também não diz que, sem `AUTH_SEGREDO`, a voz para no Compose local.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e` (faltam `88c1760` e `14b26c6`). `repos/rodar-web/STATUS.md` para em `3c494bb`. `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 9e38349 | 8 | 9 | **17** | `repos/rodar-backend/score.md` (29/11 23h10, mesmo commit da HEAD). Sobe de 16: os quatro defeitos de desenho saíram com teste. No ar ainda está `ba5c80f` |
| rodar-web | 033c898 | 8 | 8 | **16** | `repos/rodar-web/score.md` (29/11 22h46, mesmo commit da HEAD) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto (o `score.md` de 13/20 é de `cd9f62e`; a diferença é só de README). Sem commit novo |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Web e API estão no ar (`/health` todo `true`, Vercel 200), `/demo` entra sem login e a voz real tem prova em aparelho (e2e 20/20 do mobile). O `9e38349` torna o fim da ligação honesto, mas **ainda não está no ar** e cria uma falha de tudo ou nada para a voz que ninguém conferiu numa sessão real. Não há nada em `evidence/` com `sha` desde 28/11. Sobe a 8 com uma ligação real registrada depois do deploy. Se o júri pegar a voz muda, cai para 5 |
| H2 | Implementação técnica | 8 | Sobe 1, como o relatório anterior previa ("um backend com os três primeiros resolvidos levaria a 8"). Gateway com HMAC por sessão e `compare_digest`, com 4 casos negativos; fim do fallback "sessão mais recente"; "só é resposta com doca, previsão ou recusa", com o caso "alô, tchau"; `INTERRUPT` fora do lock, com teste; SDK fixado. No web: contrato `/cco/estado` testado e cache negativo. Contra: IP confiado ao cliente, limitador em memória, dois mecanismos de escalonamento em paralelo, falha silenciosa quando o segredo diverge e `MobileWebDemoPage.tsx` com 1.230 linhas |
| H3 | Impacto | 7 | Mantém. A home tem os números com fonte (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT, STF), a estadia em R$ por entrega e o OCOREN para o TMS. A correção do "alô, tchau" fortalece no código a promessa de "prova para a estadia". Não vai a 8: o benefício é estimado, sem transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura e as fontes, e o tour termina com o resumo falado e a ligação caindo na despedida. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e uma ligação real em `9e38349` registrada, a nota provável é 28-29/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Literais fictícios (`+55119000000xx`, `+55199000000xx`, `.test`, `+5511999999999` em texto de validação, `(11) 90000-0000` no teste novo, falso positivo no `rodar-logo.svg`). O risco vem do comportamento de `/demo/ligar` e da ida não declarada da voz à OpenAI |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo motorista → recebedor → CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos da rodada anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts:62,216,292,446` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`): todos placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem separação do que é de terceiros (3 RISCOS).
- OK: X1, X3 e X4 nos quatro, nenhum `.env` nem credencial versionados, main em dia com o remote, README completo em backend, web e mobile. Prazo OK.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK**, com ressalva. Vercel (200) e CloudFront (`/health` todo `true`) respondem, mas a API está em `ba5c80f`, atrás da main. No painel, usem `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam menos de 25 horas. Nesta ordem, só o que evita a desclassificação e sobe H1 e H3:

1. **Provar `9e38349` no ar antes de gravar.** Esperem o `/health` mostrar `9e38349`, façam um tour completo em aba anônima em `rodar-web-beta.vercel.app/demo`, com uma ligação real que termine na despedida, e uma segunda em que o recebedor diga só "alô, tchau". Registrem em `evidence/` o `sha`, a doca e a previsão, o que o motorista ouviu e o evento `ligacao_nao_atendida`. Se a voz ficar muda, confiram primeiro o `AUTH_SEGREDO` comum a api e worker no Secrets Manager.
   - Ganho: **H1 7→8 = +1**, e evita gravar o vídeo em cima de uma voz muda.
2. **Vídeo de até 3 min, gravado logo depois do item 1, com o link no painel e nas l.44/39/38 dos READMEs.** Roteiro: uma frase sobre o caminhão parado na doca, 1 segundo da fonte, o tour com a ligação tocando no celular, o recebedor dizendo a doca, o AvisAI repetindo e a ligação caindo no "até mais", e fecho na estadia em R$ e no registro da tentativa.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota é zero. Se o item 1 falhar e não houver correção até a tarde de 30/11, gravem mesmo assim com o que estiver no ar.
3. **Depois de gravar: parar o código e fechar o X6 pela configuração.** Só commit de documentação (link do vídeo; OpenAI Realtime/GPT-Live e Twilio SIP em "Serviços externos"; l.79 e 131; `/demo/*` em "Simulado"; `AUTH_SEGREDO` obrigatório para a voz). Esvaziem o trunk em produção ou exijam login real em `/demo/ligar`.
   - Ganho: **X6 RISCO→OK** e protege H1 8 e H2 8 durante os 12 dias de congelamento (X8).

## Observações

- O ciclo do backend foi o certo: só correções, todas com teste, sem funcionalidade nova. Falta fechar com uma ligação real registrada, e depois parar.
- O deploy de `9e38349` ainda não acabou às 23h10. Não façam tour durante o rolling deploy: um worker antigo, sem assinatura, recebe 401.
- Exponham no `/health` qual modelo de voz está ativo, e confirmem que a chave OpenAI de produção tem saldo e acesso ao modelo usado.
- Documentem no `infra/README.md` como desligar tour, ligação e reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar` em backend, web e mobile: os três STATUS estão atrás da HEAD.
