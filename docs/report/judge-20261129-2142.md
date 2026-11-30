# Judge: RODAR (projeto), 2026-11-29 21:42

Gatilho: push na main de rodar-backend eb2109e por HenryFacens.
Repositórios avaliados: rodar-backend eb2109e, rodar-web 3c494bb, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d2h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2106](judge-20261129-2106.md), 24/40): a nota **continua em 24**. Em 36 minutos entraram dois commits, de novo um em cada ponta da mesma cena, que é a ligação real no fim do tour:
- **backend `eb2109e`** feat(voz): a reserva de voz passou a ser o GPT-Live (`gpt-live-1`). Com esse modelo, a situação da operação vai por `append_thinking`, cortada em 1.800 caracteres. Se o recebedor falou e desligou sem o modelo chamar a ferramenta, a resposta é registrada pela transcrição e a ligação não fica mais `nao_atendida`. São 9 casos de teste novos. O `repos/rodar-backend/score.md` foi refeito às 21h40 sobre este commit e dá **16/20**, sem variação. Aceito, incluindo o alerta novo: qualquer "Alô? Quem fala?" agora vira `respondida`, sem doca e sem previsão.
- **web `8f74d71` + merge `3c494bb`** feat(tour): o score do web (`8f687f7`) é anterior à HEAD, então conferi este diff eu mesmo (10 arquivos, +118/−16). O campo de celular agora tem o +55 fixo e máscara. Depois da ligação, o AvisAI repete o que o recebedor disse e o que ficou registrado (`receiverCallRecap`). Há 2 testes novos de funções puras (máscara e resumo), e a espera e a narração dentro de `MobileWebDemoPage` continuam sem teste. Estimativa do judge projeto: **15/20**, sem variação.
- **mobile `97a5802`** e **keycloak `de1817a`**: não tiveram commit novo e mantêm 14 e 10.

**Conferido às 21h43 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "98774e6"`**. `eb2109e` ainda não está no ar, e `recebedor_modo` continua `"rtc"`.
- Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200. O web `3c494bb` depende do fallback por transcrição do `eb2109e` para o resumo "o recebedor disse". Enquanto o backend não sobe, quem atende e não dá doca ouve "não respondeu". A ordem combinada (backend, conferir o `/health`, depois o web) foi invertida pela segunda vez seguida.
- Os três READMEs de código ainda têm o comentário-lembrete do vídeo: backend l.44, web l.39, mobile l.38.
- `evidence/` deste repo não mudou. O commit do backend diz "verificado em ligações reais pelo tour da Demo (SIP, GPT-Live)", mas não há registro com `sha`.
- Não abri tour nem ligação, porque os dois gastam crédito pago e discam para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam 26 horas.** Nenhum README tem o link, e o painel precisa dele. Os `tour.mp4` de 1 min não contam, e o do mobile tem voz simulada. Sem o vídeo, o projeto é desclassificado. O vídeo também é o plano B do item 7.3 se a demo cair.
- **A cena do vídeo mudou de novo em ambos os lados (modelo de voz, fallback, resumo falado).** Gravem só depois de o `/health` mostrar `eb2109e` (ou o commit de correção) e de um tour completo com ligação conferido em aba anônima. Não gravem durante o deploy.
- **H1, novo (backend) e amplificado (web): falso positivo de "respondida".**
  - No `_vigiar`, qualquer fala basta para marcar `respondida`/`atendida=True`, sem doca e sem previsão.
  - Com o `3c494bb`, o AvisAI agora fala isso em voz alta no tour: "No celular, o recebedor disse: 'Alô? Quem fala?'". O motorista do produto ouve "Disseram que alô, quem fala", e o evento `ligacao_nao_atendida`, que serve de prova para a estadia e aciona o escalonamento ao CCO, deixa de sair.
  - A correção é exigir doca, previsão ou `nao_recebe` em `extrair_doca_previsao` antes de registrar pela transcrição, com 1 teste com "alô".
- **H1/H2, sem mudança: o `INTERRUPT` espera a fala em andamento terminar** (`await fala` dentro do `speech_lock`). O próprio fallback novo publica com `INTERRUPT` (`ligacoes.py:257`), assim como as respostas do CCO e as mensagens. Não há teste.
- **H2, piorou: dependência do SDK sem versão fixa.** `livekit-agents>=1.8.8` e `livekit-plugins-openai>=1.8.8` não têm teto, e agora o código usa `GPTLiveModel` e `append_thinking` (detectado por `hasattr`, que falha em silêncio). De 01/12 a 12/12 não dá para corrigir nada, e qualquer rebuild da imagem pode puxar outra versão.
- **RISCO H1 (já aconteceu uma vez): a causa do esgotamento de crédito continua aberta.** O IP vem de `X-Forwarded-For[0]`, não há teto global no `/demo/tour` nem no `/demo/sessao`, e o limitador é em memória. A reserva usa a mesma `LLM_API_KEY` do texto. Alarme de gasto na OpenAI e no LiveKit: precisa de humano, hoje.
- **RISCO X6 alto, em produção, sem mudança.** `/demo/ligar` liga para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. O `FALA_RECEBEDOR` fica em leitura aberta, e agora a tela do tour também mostra essas palavras. A voz do visitante vai à OpenAI pela reserva sem estar declarada. O consentimento no cartão ajuda com o visitante, mas não impede discar para o número de outra pessoa.
- **Declarações contraditórias, sexto relatório seguido.** Backend: as l.78 e 475 contradizem a reserva, e falta a OpenAI Realtime/GPT-Live em "Serviços externos" (l.76 e 512) e o trunk SIP e `/demo/*` em "Simulado". Web: l.313 ("sem SIP"), l.184 e 281 ("Agora RTC"). A tabela do web diz "156 no web", e contei 154 casos `test(` em `tests/*.mjs`. A diferença pode ser de contagem por subteste, mas confiram.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `98774e6` e não cita `eb2109e`. `repos/rodar-web/STATUS.md` vai até `9355b22` e não cita `8f74d71`. `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | eb2109e | 8 | 8 | **16** | `repos/rodar-backend/score.md` (29/11 21h40, mesmo commit). O falso positivo de "respondida" é novo, o `INTERRUPT` continua sem teste, e o commit não está no ar |
| rodar-web | 3c494bb | 8 | 7 | **15** | Estimativa do judge projeto. O `score.md` é de `8f687f7`, e conferi o diff até `3c494bb`: a máscara e o resumo estão limpos, com testes das funções puras, mas a página continua sem teste |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, com diferença só de README |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Web e API estão no ar (`/health` todo `true`), `/demo` entra sem login, a voz real tem prova em aparelho (e2e 20/20), e agora o tour fecha o ciclo: liga, ouve o recebedor e diz o que ficou registrado. Essa é a cena mais forte para quem nunca viu uma doca. Não sobe a 8 porque nada disso tem `sha` em `evidence/`, `eb2109e` não está no ar, o fallback novo registra um "alô" como resposta, o `INTERRUPT` atrasa e a causa do esgotamento de crédito segue aberta. Se o júri pegar a voz muda, cai para 5-6 |
| H2 | Implementação técnica | 7 | Mantém. Pontos fortes: escolha de modelo por configuração com teste dos dois ramos, normalização com testes positivos e negativos, reuso da regra determinística da contingência, e máscara e resumo no web isolados em funções puras com teste. Contra: a dependência de uma API nova do SDK por `hasattr` e sem versão fixa, a regressão do lock sem teste, nenhum teste do caso negativo do fallback, nenhum teste de contrato web↔backend, e os defeitos de desenho da Demo (IP confiado ao cliente, limitador em memória, nenhum teto global) |
| H3 | Impacto | 7 | Mantém. A home traz os números com fonte linkada (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT, STF), a estadia em R$ por entrega e o OCOREN para o TMS. A frase nova "a tentativa ficou registrada como prova pra estadia" liga a ligação à dor do financeiro. Não vai a 8 porque o benefício é estimado, sem transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura e as fontes, e o tour agora termina com o resumo falado do que o recebedor disse, um bom fecho de vídeo. Com o roteiro do relatório anterior, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com o vídeo, a voz conferida no ar com o `sha` final e um teto global de sessões, a nota provável é 27-28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais do script são fictícios (`+55119000000xx`, `+55199000000xx`, `.test`, `+5511999999999`, CPF zerado, falso positivo no `rodar-logo.svg`). O risco é de comportamento: `/demo/ligar` disca para terceiros, a fala fica em leitura aberta e o áudio vai à OpenAI sem declaração. `(31) 99157-0000` continua nos testes do backend e do web |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo motorista → recebedor → CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos do relatório anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Há possíveis telefones no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). Todos são placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo HTTPS nem a separação do que é de terceiros (3 RISCOS).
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

1. **Vídeo de até 3 min gravado sobre as URLs públicas, depois do deploy final, com o link no painel e na l.44/39/38 dos READMEs.** Comece com uma frase sobre o caminhão parado na doca, mostre a fonte, faça o tour com a ligação real e feche no resumo falado e na estadia em R$. Ganho: **H4 3→6 = +3**, e **X7 RISCO→OK**. Sem isso, a nota é zero.
2. **Um último commit só de correção no backend, até a tarde de 30/11.**
   - Fallback só com doca, previsão ou `nao_recebe` (1 teste com "alô").
   - `INTERRUPT` fora do `speech_lock` (1 teste).
   - Versões de `livekit-agents` e `livekit-plugins-openai` fixas com `==`.
   - IP por `CloudFront-Viewer-Address` e um teto global no `/demo/tour` e no `/demo/sessao`.
   - Depois, um tour completo no ar registrado em `evidence/` com o `sha`, o modelo que atendeu, a doca e a previsão.
   - Ganho: **H1 7→8 = +1** e **H2 7→8 = +1**, e evita a queda para 5 se a voz cair durante os 12 dias congelados.
3. **Blindar `/demo/ligar` ou deixar o trunk vazio em produção (503) e esconder o cartão, e corrigir as declarações dos READMEs** (OpenAI Realtime/GPT-Live e Twilio SIP em serviços externos, `/demo/*` em simulado, web l.184/281/313). Ganho: **X6 RISCO→OK**, e protege o H2 de um júri que leia o README contra o código.

## Observações

- Três commits seguidos no D-1 mexeram no caminho de voz (lock de fala, troca de modelo, fallback). Cada troca de modelo no fim muda o que o júri vai ouvir. Daqui até 30/11 23h59: só correções com teste, deploy do backend antes do web, conferir o `/health` e fazer um tour completo antes de gravar.
- Exponham no `/health` qual modelo de voz está ativo (Gemini ou GPT-Live) e confirmem que a chave OpenAI de produção tem saldo e acesso a `gpt-live-1`.
- Documentem no `infra/README.md` como desligar o tour, a ligação e a reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- Rodem `/registrar` nos três repos de código: os três STATUS estão atrás da HEAD.
- Na próxima rodada, confiram se o `/health` mostra `eb2109e` ou um commit posterior.
