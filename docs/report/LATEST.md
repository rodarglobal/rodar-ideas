# Judge: RODAR (projeto), 2026-11-29 20:40

Gatilho: push na main de rodar-backend 091fa5b por HenryFacens.
Repositórios avaliados: rodar-backend 091fa5b, rodar-web 8f687f7, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d3h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-0026](judge-20261129-0026.md), 24/40): a nota **fica em 24**. Em 20 horas entrou um único commit, no backend, e ele não é de produto: é a resposta a um incidente.
- **backend `091fa5b`** feat(voz): o crédito de voz do LiveKit Inference acabou (429, `inference_quota_exceeded`) e o agente passou a entrar **mudo** em todas as salas da demo pública. Agora, antes de cada sessão, o worker consulta o gateway. Se vier 429, a sessão usa `gpt-realtime` direto na OpenAI com `LLM_API_KEY`. São 4 testes novos (`respx`). O `repos/rodar-backend/score.md` foi refeito às 20h39 sobre `091fa5b` e dá **16/20** (sem variação). Aceito.
- **web `8f687f7`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 15, 14 (estimativa do judge projeto; o `score.md` de 13/20 é de `cd9f62e`, anterior à HEAD, com diferença só de README) e 10.
- **O que piorou, fora da nota:** o risco que os três últimos relatórios apontaram (crédito esgotado por falta de teto global no `/demo/tour`) **aconteceu**, e a causa continua no código. E os três bloqueios seguem abertos pelo quarto relatório seguido: vídeo, blindagem da Demo e prova de ligação real contra a AWS.

**Conferido às 20h41 (-03):**
- `/health` do CloudFront: `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, mas com **`sha: "bd28856"`**. O `091fa5b` (de 20h38) **ainda não está no ar**. Até o deploy terminar, a produção roda sem a reserva, e a voz provavelmente continua muda.
- Vercel: `/home`, `/demo`, `/mobile-web` e `/dashboard/operator` respondem 200.
- `https://rodarglobal.github.io/rodar-mobile/` continua 404, mas o README do mobile (l.31) já aponta para `/mobile-web` (desde `7cc5f45`). Ok.
- Os três READMEs de código ainda têm o comentário-lembrete do vídeo: backend l.44, web l.39, mobile l.38.
- Não abri tour nem ligação, porque gastam crédito pago.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam 27 horas.** Nenhum README tem o link. Os `tour.mp4` de 1 min não contam, e o do mobile tem voz simulada. Sem o vídeo, o projeto é desclassificado. Com a voz já tendo ficado muda uma vez, o vídeo também é o plano B do item 7.3: se a demo cair durante a avaliação, o júri só vê o vídeo e o código.
- **RISCO H1 (agora real): a voz da demo pública ficou muda em 29/11, e a causa não foi corrigida.**
  - `/demo/tour` só tem limite por IP, e o IP vem de `X-Forwarded-For[0]`, que quem chama controla. Não há teto global, e o limitador fica em memória.
  - A reserva só muda a conta que vai esgotar. Ela usa a `LLM_API_KEY`, a mesma do gateway de texto. O próximo esgotamento derruba a voz **e** o texto juntos.
  - A reserva depende de `livekit.agents.inference._utils`, um módulo privado, e de o gateway responder 429 a um GET, sem versão fixa em `requirements.txt` (`livekit-agents>=1.8.8`). Se isso mudar, o `except Exception` mantém o Gemini e o agente volta a ficar mudo, sem erro visível.
  - O código fica congelado de 01/12 a 12/12. Durante 12 dias, só a configuração e o saldo protegem a demo.
- **RISCO X6 alto, em produção, sem mudança.** `/demo` abre sem login, e `/auth/sso` dá token sem senha. `/demo/ligar` liga para qualquer celular brasileiro: o aceite é um booleano do cliente, e o IP pode ser forjado. A fala de quem atende vira `FALA_RECEBEDOR` em `/eventos`, `/cco/estado` e `/cco/stream`, de leitura aberta. Novo: com a reserva, a voz do visitante (que fala o próprio celular no tour) vai também para a OpenAI, e isso não está declarado.
- **H1: nenhuma ligação real nem tour completo provados contra a AWS.** Não há nada em `evidence/` com o `sha`. No fluxo do produto (`recebedor_modo: "rtc"`), a ligação ao recebedor termina `nao_atendida`.
- **Declarações contraditórias, quarto relatório seguido.** Web l.313 ("sem SIP ou chamada telefônica") e l.184 e 281 ("Agora RTC"). Backend l.36 (o app do motorista "não tem demo web própria", mas `/mobile-web` está no ar), tabela "Serviços externos" sem OpenAI Realtime nem Twilio SIP, e as linhas 28, 62, 77 e 79 descrevendo a voz como só Gemini.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` cobre `bd28856` e não cita o incidente nem `091fa5b`. `repos/rodar-web/STATUS.md` para em `7421afa`. `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 091fa5b | 8 | 8 | **16** | `repos/rodar-backend/score.md` (29/11 20h39, mesmo commit). A reserva tem testes, mas ainda não está no ar, e a causa do esgotamento segue aberta |
| rodar-web | 8f687f7 | 8 | 7 | **15** | `repos/rodar-web/score.md` (29/11 00h24, mesmo commit) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, anterior à HEAD. Diferenças só de README, e o link da demo já foi corrigido |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém, por pouco. Web e API estão no ar, `/demo` entra sem login, e a voz real tem prova em aparelho (e2e 20/20 no mobile). Mas a voz da demo pública ficou muda em 29/11, e às 20h41 a correção (`091fa5b`) ainda não estava em produção. Nenhum tour nem ligação real está registrado contra a AWS. Um visitante ainda pode esgotar o crédito de novo. Se o júri pegar a voz muda, cai para 5-6 |
| H2 | Implementação técnica | 7 | Mantém. A reserva está bem desenhada (só entra com recusa explícita, tem 4 testes e usa o plugin oficial), mas depende de um módulo privado do SDK, as versões não são fixas e uma chave cobre dois usos críticos. Continuam os defeitos de desenho da Demo: IP confiado ao cliente, limitador em memória, nenhum teto global, transcrição em leitura aberta e nenhum teste de contrato web↔backend |
| H3 | Impacto | 7 | Mantém. A home mostra os números com fonte linkada (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT, STF), a estadia em R$ por entrega e o OCOREN para o TMS. Não vai a 8 porque o benefício é estimado, sem transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home já tem a frase de abertura e a prova (Fontes). Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com o vídeo, a demo com voz conferida no ar e um teto global de sessões, a nota provável é 27-28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais apontados pelo script são fictícios (`+55119000000xx`, `+55199000000xx`, `.test`, `+5511999999999`, CPF zerado, falso positivo no `rodar-logo.svg`). O risco é de comportamento: `/demo/ligar` disca para terceiros, a fala fica em leitura aberta, e agora o áudio pode ir à OpenAI sem declaração. Troquem `(31) 99157-0000` em `test_demo.py` pelo padrão `9000000xx` |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração (trunk vazio, `LIVEKIT_RESERVA_MODELO` vazio, saldo) |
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
| S4 | Demo HTTPS no ar | **OK, com ressalva.** Vercel e CloudFront respondem, mas a voz ficou muda hoje e a correção ainda não está no ar. No painel, usem `rodar-web-beta.vercel.app/home`. Conferir em aba anônima, com voz, depois do deploy de `091fa5b` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam 27 horas. A prioridade é o que evita a desclassificação e o que protege H1.

1. **Gravar o vídeo de 3 min até a noite de 30/11 e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Abram com a frase da home e um segundo da seção Fontes.
   - Depois, `/demo` sem login e o tour por voz, com o celular de alguém do time tocando na ligação ao "recebedor". Mostrem o escalonamento em `/dashboard/operator` e fechem com a estadia em R$ e o OCOREN.
   - Se a voz em produção falhar na hora de gravar, gravem a voz real no Galaxy A15 (o e2e já roda) e digam isso no vídeo.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que mantém o projeto na disputa.
2. **Confirmar a voz no ar com `091fa5b` e fechar a causa do esgotamento.**
   - Esperem o `/health` mostrar `091fa5b`, abram um tour completo em aba anônima e registrem em `evidence/` o `sha`, o modelo que atendeu (o log do worker diz) e um print.
   - Num commit pequeno: `_ip()` pelo `CloudFront-Viewer-Address` ou pelo **último** `X-Forwarded-For`, um teto global de sessões simultâneas no `/demo/tour` e no `/demo/sessao` (por exemplo, 5), `livekit-agents` e `livekit-plugins-openai` com versão fixa (`==`), e nada de `FALA_RECEBEDOR` da Demo em leitura aberta.
   - Ponham hoje um alarme de gasto na OpenAI e no LiveKit. Isso é configuração, não código.
   - Retorno: **H1 fica em 7 (evita 7→5 se o júri pegar a voz muda) e sobe 7→8 = +1 com a prova no ar; X6 RISCO→OK; H2 7→8 = +1.**
3. **Corrigir as declarações que o júri lê, no mesmo commit do item 2.** No backend: a tabela "Serviços externos" com OpenAI Realtime e Twilio SIP, a l.36 apontando para `/mobile-web`, e `/demo/*` e o trunk SIP em "Simulado / pré-existente". No web: l.184 e 281 (LiveKit) e l.313 (a ligação real existe). Se o trunk não for blindado, deixem-no vazio em produção (503) e escondam o cartão de ligação.
   - Retorno: o "o que é simulado" deixa de se contradizer, o que protege H2 e evita perder ponto de H4 num júri que lê o README. Sem ponto novo direto, mas tira o motivo para descontar.

## Observações

- O incidente confirma o que os três últimos relatórios diziam: a maior ameaça à nota não é o código, é o custo da demo aberta. De 01/12 a 12/12 não pode haver commit. Documentem no `infra/README.md` como desligar o tour e o `/ligar`, trocar o modelo e esvaziar `LIVEKIT_RESERVA_MODELO` só pela configuração, e confirmem que a chave OpenAI de produção tem acesso a `gpt-realtime` e saldo.
- Exponham no `/health` qual modelo de voz está ativo e se o trunk SIP está configurado. É a forma mais barata de saber, durante a avaliação, se o júri está vendo a voz.
- Depois deste commit, só correções que evitam incidente. Nada de endpoint nova nem de mexer na home, `/demo` ou `MobileWebDemoPage` antes de gravar o vídeo.
- `PLAN.md` continua com fases-modelo e sem um *Demo path* concreto. O roteiro do item 1 acima pode servir de *Demo path*.
- Pendências do time, fora da nota: `/registrar rodar-backend` (incidente e `091fa5b`), `/registrar rodar-web`, `/registrar rodar-mobile` e o `/adr` da troca Agora → LiveKit (o `CLAUDE.md` ainda cita a Agora como stack de voz).
- Mantenham a ordem de deploy até o fim: backend, conferir o `/health`, depois web.
