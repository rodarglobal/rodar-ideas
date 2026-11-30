# Judge: RODAR (projeto), 2026-11-29 22:32

Gatilho: push na main de rodar-backend ba5c80f por HenryFacens.
Repositórios avaliados: rodar-backend ba5c80f, rodar-web 3c494bb, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d1h (cerca de 25h) para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2142](judge-20261129-2142.md), 24/40): a nota **continua em 24**. Só o backend mudou.
- **backend `88c1760` + merge `ba5c80f`** feat(voz): a ligação ao recebedor cai na despedida (`_DesligaNaDespedida`, regex `eh_despedida` ancorada no fim da fala, novo `POST /v1/voice/encerrar`, `_fechar()` extraído e `sessoes.encerrar` idempotente). São 7 arquivos, +219/−2, e 6 casos de teste novos. O `repos/rodar-backend/score.md` foi refeito às 22h30 sobre este mesmo commit e dá **16/20**, sem variação. Aceito, junto com os dois alertas novos dele:
  - o falso positivo de "respondida" ficou **mais provável**, porque agora um "Alô? Quem fala? Tchau" encerra a ligação sozinho e cai direto no fallback por transcrição;
  - `/v1/voice/encerrar` muda estado sem autenticação e, sem o header `X-Avisai-Sessao`, pega a sessão ativa mais recente.
- **web `3c494bb`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 15, 14 e 10 (estimativas do judge projeto, como na rodada anterior).

**Conferido às 22h33 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "eb2109e"`**. O `ba5c80f` ainda não está no ar. `recebedor_modo` continua `"rtc"` e `ligar_recebedor_na_aproximacao` está `true`.
- Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200.
- Os três READMEs de código continuam com o comentário-lembrete do vídeo: backend l.44, web l.39, mobile l.38.
- A pasta `evidence/` não tem nenhum tour nem ligação real registrados com `sha`.
- Não abri tour, não fiz ligação e não chamei `/v1/voice/encerrar`, porque gastam crédito, discam para telefone real ou derrubam uma ligação em andamento.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 25 horas.** Nenhum README tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam (o do mobile tem voz simulada). Sem o vídeo, o projeto é desclassificado, e pelo item 7.3 ele também é o plano B se a demo cair.
- **Quarto commit seguido no caminho de voz no D-1, e nenhum com ligação real registrada.** A cena final do vídeo (ligação ao recebedor, resumo falado, despedida) mudou de novo. Gravem só depois de o `/health` mostrar o `sha` final e de um tour completo com ligação, conferido em aba anônima.
- **H1, piorou: falso positivo de "respondida".** `_fechar` registra a resposta pela transcrição sempre que alguém falou, sem exigir doca, previsão ou `nao_recebe`. Com a despedida automática, "Alô? Quem fala? Tchau" agora encerra a ligação e vira `respondida`. O web `3c494bb` repete essa fala em voz alta no tour ("o recebedor disse: 'Alô, quem fala, tchau'"), e o `ligacao_nao_atendida`, que é a prova para a estadia e o gatilho do escalonamento ao CCO, deixa de sair. A correção é de 3 linhas, mais 1 teste.
- **H2, novo: `/v1/voice/encerrar` sem autenticação.** O mesmo vale para `/v1/voice/turn` e `/tool`. Um júri de H2 que leia `api/llm.py` vê um endpoint anônimo que derruba a ligação em andamento. A correção é um segredo compartilhado entre o worker e o backend.
- **H1/H2, sem mudança:** o `INTERRUPT` continua dentro do `speech_lock`, sem teste. `livekit-agents` e `livekit-plugins-openai` continuam sem versão fixa. O código novo depende de mais uma API do SDK (`current_speech.wait_for_playout`) dentro de um `except: pass`.
- **RISCO de custo e de H1 na avaliação, sem mudança:** não há teto global no `/demo/tour` nem no `/demo/sessao`, o IP vem de `X-Forwarded-For[0]`, o limitador fica em memória, e a reserva usa a mesma `LLM_API_KEY`. O crédito já se esgotou uma vez. Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. O `FALA_RECEBEDOR` fica em leitura aberta, e a voz do visitante vai à OpenAI pela reserva sem estar declarada.
- **Declarações contraditórias, sétimo relatório seguido:** backend l.78 e 475 (reserva), OpenAI Realtime/GPT-Live fora de "Serviços externos" (l.76 e 512), trunk SIP e `/demo/*` fora de "Simulado". Web l.313 ("sem SIP"), l.184 e 281 ("Agora RTC").
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` cita no máximo `98774e6`/`eb2109e` e não traz `88c1760` (despedida). `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | ba5c80f | 8 | 8 | **16** | `repos/rodar-backend/score.md` (29/11 22h30, mesmo commit da HEAD). A despedida está bem desenhada, mas o fallback com "alô" ficou mais provável, o endpoint novo não pede autenticação e o commit ainda não está no ar |
| rodar-web | 3c494bb | 8 | 7 | **15** | Estimativa do judge projeto (o `score.md` é de `8f687f7`; o diff até `3c494bb` foi conferido às 21h42). Sem commit novo |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto (o `score.md` de 13/20 é de `cd9f62e`, com diferença só de README) |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Web e API estão no ar (`/health` todo `true`), `/demo` entra sem login, a voz real tem prova em aparelho (e2e 20/20), e o tour fecha o ciclo: liga para o recebedor, ouve, resume e agora desliga como uma ligação de verdade. Não sobe a 8: não há nada em `evidence/` com `sha`, a produção está um commit atrás (`eb2109e`), o fallback transforma "alô, tchau" em resposta e o AvisAI fala isso em voz alta, e a causa do esgotamento de crédito continua aberta. Se o júri pegar a voz muda, cai para 5-6 |
| H2 | Implementação técnica | 7 | Mantém. Pontos fortes: a regex ancorada com casos negativos, o `_fechar` reaproveitado em vez de duplicado, o encerramento idempotente, a saída segura `delete_room` testada com backend em 503, e as funções puras do web com teste. Contra: um endpoint anônimo que muda estado com fallback para "a sessão mais recente", o lock do `INTERRUPT` sem teste, o SDK sem versão fixa e com `except: pass`, nenhum teste de contrato web↔backend e os defeitos de desenho da Demo (IP confiado ao cliente, limitador em memória) |
| H3 | Impacto | 7 | Mantém. A home tem os números com fonte linkada (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT, STF), a estadia em R$ por entrega e o OCOREN para o TMS. Não vai a 8: o benefício é estimado, sem transportadora, recebedor ou piloto. O falso positivo enfraquece a promessa de "prova para a estadia" se o júri cair nele |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura e as fontes, e o tour agora termina com o resumo falado e a ligação caindo na despedida, que é um bom fecho. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com o vídeo, a voz conferida no ar com o `sha` final e o fallback corrigido, a nota provável é 27-28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais do script são fictícios (`+55119000000xx`, `+55199000000xx`, `.test`, `+5511999999999`, CPF zerado, falso positivo no `rodar-logo.svg`). O risco vem do comportamento: `/demo/ligar` disca para terceiros, a fala fica em leitura aberta e o áudio vai à OpenAI sem declaração. `(31) 99157-0000` continua nos testes |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo motorista → recebedor → CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos da rodada anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Há possíveis telefones no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts:62,216,292,446` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). Todos são placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem a separação do que é de terceiros (3 RISCOS).
- Deram OK: X1, X3 e X4 nos quatro, nenhum `.env` nem credencial versionados, a main em dia e o README completo em backend, web e mobile.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK, com ressalva.** Vercel e CloudFront respondem (200, `/health` todo `true`), mas a produção está em `eb2109e`, atrás da main. A voz não foi conferida nesta rodada. No painel, usem `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam menos de 26 horas. Nesta ordem, só o que evita a desclassificação e sobe H1 e H3:

1. **Vídeo de até 3 min sobre as URLs públicas, depois do deploy final, com o link no painel e nas l.44/39/38 dos READMEs.**
   - Roteiro: abram com uma frase sobre o caminhão parado na doca, mostrem a fonte por 1 segundo, façam o tour com a ligação real e fechem no resumo falado, na ligação caindo no "até mais" e na estadia em R$.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota é zero.
2. **Um último commit só de correção no backend, até a tarde de 30/11, sem nada novo.**
   - `_fechar` só registra `respondida` com doca, previsão ou `nao_recebe` (1 teste com "alô, tchau").
   - Segredo compartilhado em `/v1/voice/*`, sem o fallback para "a sessão mais recente".
   - `livekit-agents` e `livekit-plugins-openai` fixos com `==`, e o `INTERRUPT` fora do `speech_lock` (1 teste).
   - Depois, um tour completo no ar registrado em `evidence/` com o `sha`, o modelo que atendeu, a doca e a previsão.
   - Ganho: **H1 7→8 = +1** e **H2 7→8 = +1**. Também evita a queda para 5 se a voz falhar durante os 12 dias congelados.
3. **Blindar `/demo/ligar` (ou deixar o trunk vazio em produção, com 503, e esconder o cartão) e corrigir as declarações dos READMEs** (OpenAI Realtime/GPT-Live e Twilio SIP em serviços externos, `/demo/*` em simulado, web l.184/281/313).
   - Ganho: **X6 RISCO→OK**, e protege o H2 de um júri que compare o README com o código.

## Observações

- São quatro commits seguidos no D-1 mexendo no caminho de voz (lock de fala, troca de modelo, fallback e despedida), e nenhum tem ligação real registrada depois. Daqui até 30/11 23h59: só correções com teste, deploy do backend antes do web, conferir o `/health`, um tour completo e, só então, gravar.
- Exponham no `/health` qual modelo de voz está ativo e confirmem que a chave OpenAI de produção tem saldo e acesso a `gpt-live-1`.
- Documentem no `infra/README.md` como desligar o tour, a ligação e a reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Isso não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito em algum lugar antes do congelamento.
- Rodem `/registrar` em backend e mobile: os dois STATUS estão atrás da HEAD.
- Na próxima rodada, confiram se o `/health` mostra `ba5c80f` ou um commit posterior.
