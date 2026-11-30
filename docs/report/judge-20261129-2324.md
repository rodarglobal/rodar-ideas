# Judge: RODAR (projeto), 2026-11-29 23:24

Gatilho: push na main de rodar-web 7432537 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 51ae3c5, rodar-web 7432537, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam cerca de 24h35 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2316](judge-20261129-2316.md), 25/40): **a nota não muda.** Só o web mudou.
- **web `033c898` → `7432537`**: três commits com 3 linhas no total. `0ef62bf` (e o merge `d2b1bbd`) troca, num comentário de `formatMobileInput`, um celular com cara de real por `11900000000`. `7432537` faz o link **Demo do app mobile** do menu da home (`HomeNav.tsx:36`) apontar para `/dashboard/mobile-demo`, que exige sessão, em vez de `/mobile-web`, que é pública. O `repos/rodar-web/score.md` foi refeito às 23h23 sobre `7432537` e mantém **16/20**. Aceito.
- **backend `51ae3c5`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 17 (score.md no mesmo commit), 14 e 10 (estimativas do judge projeto).

**O link novo do menu é um passo para trás para o júri.** O botão fica ao lado de "Ver a demo" (`HomeNav.tsx:36-37`), com o mesmo destaque. Um jurado sem sessão que clique nele cai em `/login`, sem saber que a Demo não pede senha. O rodapé (`HomeFooter.tsx:22`) continua em `/mobile-web`, então a mesma demo tem duas portas diferentes. Foi decisão do time (`repos/rodar-web/STATUS.md`, topo). Não derruba H1, porque o CTA principal (`HomeHero.tsx:35`, `DEMO_ENTRY`) entra direto, mas é exatamente o atrito que o item 7.4 pune.

**Conferido às 23h25 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, agora com **`sha: "51ae3c5"`**. A produção é a HEAD da main. Como `51ae3c5` só traz documentação sobre `9e38349`, o caminho de voz no ar continua sem nenhuma sessão real registrada depois do gateway assinado.
- Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200.
- Nenhum README tem o link do vídeo. O backend não tem commit novo, então `evidence/demo-ao-vivo-2026-11-29.md` continua sem ligação feita na versão no ar.
- Não abri tour, não fiz ligação e não rodei a suíte: isso gasta crédito, disca para telefone real, e esta CI não tem Postgres.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 24h35.** Nenhum dos quatro READMEs tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é desclassificado. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1: nenhuma sessão de voz passou pelo gateway assinado (`9e38349`), que é o que está no ar (`51ae3c5`).** Se api e voice-agent não lerem o mesmo `AUTH_SEGREDO`, toda chamada do worker volta 401 e o agente fica mudo. O risco é baixo, mas falta a prova. Uma ligação igual à 53 resolve.
- **H1, atrito novo no web:** "Demo do app mobile", no menu da home, leva a `/login` para quem não tem sessão. Voltem para `/mobile-web` ou para `DEMO_ENTRY` com destino na demo mobile. É uma linha.
- **RISCO de H1 na avaliação e de custo:** o LiveKit Inference está sem crédito (429), então a voz depende do saldo da chave OpenAI (`gpt-live-1`). Não há teto global no `/demo/tour` nem no `/demo/ligar`, o IP vem de `X-Forwarded-For[0]` e o limitador fica em memória. Se o saldo acabar entre 01/12 e 12/12, a demo fica muda e não dá para corrigir por commit (X8). Alarme de gasto: precisa de humano.
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. A voz de quem atende vai à OpenAI, e isso não está declarado.
- **Declaração contradita pela própria evidência:** o README do backend fala só em Gemini Live, mas a evidência mostra `gpt-live-1` na OpenAI. Faltam OpenAI Realtime/GPT-Live e o trunk SIP em "Serviços externos", e `/demo/*` em "Simulado / pré-existente".
- **A melhor prova de H1 continua escondida:** o "Ver sem instalar nada" do backend (l.38) e o do mobile (l.32) apontam para `evidence/validacao.md`, não para `evidence/demo-ao-vivo-2026-11-29.md`.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` ainda diz que o link do menu está "Não commitado", mas ele já está em `7432537`. Também não cita `0ef62bf` e fala em 146 testes, quando são 171 (o README diz 156). `repos/rodar-backend/STATUS.md` vai até `eb2109e` e ainda diz que a ligação ao recebedor "nunca é atendida de verdade". `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 51ae3c5 (no ar, `/health`) | 8 | 9 | **17** | `repos/rodar-backend/score.md` (29/11 23h15, mesmo commit da HEAD) |
| rodar-web | 7432537 | 8 | 8 | **16** | `repos/rodar-web/score.md` (29/11 23h23, mesmo commit da HEAD) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` de 13/20 é de `cd9f62e` (28/11 12h33, com mais de 1 dia). Até a HEAD só mudou o README, incluindo o link da Vercel, que responde 200 |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem `score.md` e sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Web e API estão no ar (`/health` todo `true` em `51ae3c5`, Vercel 200), "Ver a demo" entra sem login, e há duas provas de voz real: o e2e 20/20 no celular (mobile) e as ligações 53 e 54 pela demo pública, com doca e previsão registradas (`evidence/demo-ao-vivo-2026-11-29.md`). Não vai a 8: a prova é de `ba5c80f`, e a versão no ar mudou o caminho de voz sem nenhuma sessão real depois disso. A voz depende de um modelo reserva, e agora um dos dois botões de demo do menu passa por `/login`. Se o júri pegar a voz muda, cai para 5 |
| H2 | Implementação técnica | 8 | Mantém, porque o código novo são 3 linhas. A operação é rastreável (CloudWatch, `GET /ligacoes`, `/eventos`, `sha` no `/health`), e a CI dos três repos tem lint, testes e build. Contra: IP confiado ao cliente, limitador em memória, dois mecanismos de escalonamento em paralelo, falha silenciosa quando o segredo diverge, `MobileWebDemoPage.tsx` com 1.230 linhas, `useTrip.ts` com 1.549, duas rotas para a mesma demo e um README que contradiz a evidência sobre o modelo de voz |
| H3 | Impacto | 7 | Mantém. A home traz números com fonte: 5h09 de espera média e 11h40 em CD na Grande SP (IER 2025/SETCESP), 91% que não recebem a estadia (CNTA) e a Lei 11.442 (ANTT). Mostra também a conta de R$ 525 por entrega, R$ 113 mil por mês numa frota de 50, e o OCOREN para o TMS. A cena "Doca 1 daqui 20 minutos" mostra o fluxo de informação entre recebedor, registro e CCO. Não vai a 8: o benefício é estimado, sem transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura e as fontes, e a cena das ligações 53 e 54 está pronta para gravar. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e uma ligação real registrada na versão no ar, a nota provável é 28-29/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Só literais fictícios (`+5519900000002`, `+5511900000001`, `.test`, `+5511999999999` em texto de validação, CPF zerado num html de `docs/RODAR-telas`, falso positivo no `rodar-logo.svg`). `0ef62bf` tirou do código atual o último celular com cara de real, que segue no histórico (não reescrevam). O risco vem de `/demo/ligar` e da voz enviada à OpenAI sem declaração |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo entre motorista, recebedor e CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos da rodada anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend (`.env.example`, `settings.py`, `seed.py`, `demo.py`), no web (`dispatch.ts:216,446` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). Todos são placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem separação do que é de terceiros (3 RISCOS).
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, README completo em backend, web e mobile.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK**: Vercel (200) e CloudFront (`/health` todo `true`, `51ae3c5`). No painel, usem `rodar-web-beta.vercel.app/home`. Precisa de humano: abrir em aba anônima e manter no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam menos de 25 horas. Nesta ordem, só o que evita a desclassificação e sobe H1 e H3:

1. **Vídeo de até 3 min, com o link no painel e nas l.44/39/38 dos READMEs de backend, web e mobile.** Roteiro para um júri sem ninguém de logística: uma frase sobre o caminhão parado na doca ("11h40 num CD, e 9 em cada 10 não recebem pela espera"), um segundo da fonte, o tour com a ligação tocando no celular, o recebedor dizendo a doca, o AvisAI repetindo e desligando no "até mais", e fecho na estadia em R$ e no registro.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota vira zero.
2. **Antes de gravar, uma ligação real pela demo pública, na versão no ar (`51ae3c5`), registrada em `evidence/demo-ao-vivo-2026-11-29.md`.** Repitam o tour em aba anônima em `rodar-web-beta.vercel.app/demo`, com uma ligação que informe a doca. Anotem o `sha`, a doca e a previsão, a despedida e o tempo até cair. Se a voz ficar muda, confiram primeiro o `AUTH_SEGREDO` comum a api e worker.
   - Ganho: **H1 7→8 = +1**, e evita gravar sobre uma voz muda.
3. **Depois de gravar, um único commit de documentação por repo, e então parar.** No web, aproveitem para voltar o link "Demo do app mobile" para `/mobile-web` ou `DEMO_ENTRY`, que é uma linha. No backend: link de `evidence/demo-ao-vivo-2026-11-29.md` na l.38 (e no mobile, l.32), OpenAI GPT-Live e trunk SIP em "Serviços externos", `/demo/*` em "Simulado". Na operação: saldo e alarme de gasto na chave OpenAI, e trunk esvaziado em produção ou login real em `/demo/ligar`.
   - Ganho: evita **H1 7→6 (−1)** se o jurado parar no `/login`, leva **X6 RISCO→OK** e protege H2 8 durante o congelamento (X8).

## Observações

- Cada push dispara deploy. Este foi às 23h21 de 29/11. Gravem o vídeo sobre um commit com CI verde e não mexam em `/home`, `/demo` e `MobileWebDemoPage` depois disso.
- Exponham no `/health` qual modelo de voz está ativo (Gemini ou reserva). Assim, a ida da voz à OpenAI aparece na demo e não só no log.
- Documentem no `infra/README.md` como desligar tour, ligação e reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Isso não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar` em backend, web e mobile: os três STATUS estão atrás da HEAD.
