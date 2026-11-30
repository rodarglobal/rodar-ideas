# Judge: RODAR (projeto), 2026-11-29 23:47

Gatilho: push na main de rodar-web 27b37b4 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 51ae3c5, rodar-web 27b37b4, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam cerca de 24h10 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2324](judge-20261129-2324.md), 25/40): **a nota não muda.** Só o web mudou.
- **web `7432537` → `27b37b4`**: um commit de conteúdo. Ele traz `evidence/validacao-campo.md` (conversas informais com pessoas de um supermercado em Sorocaba e de uma distribuidora de alimentos em Itu, com esperas de "até 2 dias" e "até 10 dias"), a seção **Em campo** (`#campo`) na home, em pt-BR e en, e o link no README (l.33 e l.45). A estadia de cada relato sai de `stayValue`, a mesma regra da Demo (R$ 3.225 e R$ 17.625, e a conta bate). O `repos/rodar-web/score.md` foi refeito às 23h45 sobre `27b37b4` e mantém **16/20**. Aceito.
- **backend `51ae3c5`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 17 (score.md no mesmo commit), 14 e 10 (estimativas do judge projeto; o `score.md` do mobile é de `cd9f62e`, 28/11 12h33, com mais de 1 dia, e o que mudou até a HEAD é README).

**O commit é a primeira evidência primária do projeto, e por isso não sobe o H3.** Ele é honesto sobre os limites: relatos, nenhuma medição, amostra de conveniência, nenhum piloto. Para um júri de dados/ML e de economia, isso confirma que a dor existe fora da Grande SP, mas não mede o efeito do produto. Pela rubrica, o 7-8 pede "dor com evidência brasileira, benefício estimado em horas ou R$", e isso já estava cumprido pelo IER 2025 e pela calculadora. O 9 pede "efeito medido com usuário real ou piloto", e o próprio registro diz que ainda não há. O H3 fica em 7, agora com mais folga, sem chegar a 8. Há também um tropeço: o terceiro cartão da seção (`src/assets/locales/home.ts:194`) diz **"A causa é a falta de aviso."** como fato, quando o registro diz que os entrevistados falaram em "falta de planejamento antecipado da chegada", e que a ligação com o aviso é "na nossa leitura". Um jurado cético que abra o `evidence/` vai notar o salto, e isso tira credibilidade do resto.

**Conferido às 23h47 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com `sha: "51ae3c5"`. Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200.
- Nenhum README tem o link do vídeo. `evidence/demo-ao-vivo-2026-11-29.md` continua sem ligação feita na versão no ar (`9e38349`/`51ae3c5`).
- O link "Demo do app mobile" do menu continua em `/dashboard/mobile-demo`, que passa por `/login`.
- Não abri tour, não fiz ligação e não rodei a suíte: isso gasta crédito, disca para telefone real, e esta CI não tem Postgres nem `node_modules`.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 24h.** Nenhum dos quatro READMEs tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é desclassificado. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1: nenhuma sessão de voz passou pelo gateway assinado (`9e38349`), que é o que está no ar (`51ae3c5`).** Se api e voice-agent não lerem o mesmo `AUTH_SEGREDO`, o agente fica mudo. O risco é baixo, mas falta a prova. Uma ligação igual à 53 resolve.
- **H1, atrito no web (sem mudança):** "Demo do app mobile", no menu da home, leva a `/login` para quem não tem sessão, ao lado de "Ver a demo", que entra direto. É uma linha.
- **H3, afirmação sem lastro (novo):** "A causa é a falta de aviso." (`home.ts:194`) vai além do que o `evidence/validacao-campo.md` sustenta. Troquem por algo fiel ao relato, como "A causa: ninguém sabe quando o caminhão chega".
- **RISCO de H1 na avaliação e de custo:** o LiveKit Inference está sem crédito (429), então a voz depende do saldo da chave OpenAI (`gpt-live-1`). Não há teto global no `/demo/tour` nem no `/demo/ligar`, o IP vem de `X-Forwarded-For[0]` e o limitador fica em memória. Se o saldo acabar entre 01/12 e 12/12, a demo fica muda e não dá para corrigir por commit (X8).
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. A voz de quem atende vai à OpenAI, e isso não está declarado.
- **Declaração contradita pela própria evidência:** o README do backend fala só em Gemini Live, mas a evidência mostra `gpt-live-1` na OpenAI. Faltam OpenAI Realtime/GPT-Live e o trunk SIP em "Serviços externos", e `/demo/*` em "Simulado / pré-existente".
- **A melhor prova de H1 continua escondida:** o "Ver sem instalar nada" do backend, do web e do mobile não aponta para `evidence/demo-ao-vivo-2026-11-29.md`.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para em `033c898` (não cita `0ef62bf`, `7432537` nem `27b37b4`, e fala em 146 testes, quando são 171). `repos/rodar-backend/STATUS.md` vai até `eb2109e`, e `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 51ae3c5 (no ar, `/health`) | 8 | 9 | **17** | `repos/rodar-backend/score.md` (29/11 23h15, mesmo commit da HEAD) |
| rodar-web | 27b37b4 | 8 | 8 | **16** | `repos/rodar-web/score.md` (29/11 23h45, mesmo commit da HEAD) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` de 13/20 é de `cd9f62e` (com mais de 1 dia). Até a HEAD só mudou o README, incluindo o link da Vercel, que responde 200 |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem `score.md` e sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Web e API estão no ar (`/health` todo `true` em `51ae3c5`, Vercel 200), "Ver a demo" entra sem login, e há duas provas de voz real: o e2e 20/20 no celular (mobile) e as ligações 53 e 54 pela demo pública, com doca e previsão registradas. Não vai a 8: a prova é de `ba5c80f`, e a versão no ar mudou o caminho de voz sem nenhuma sessão real depois disso. A voz depende de um modelo reserva, e um dos dois botões de demo do menu passa por `/login`. Se o júri pegar a voz muda, cai para 5 |
| H2 | Implementação técnica | 8 | Mantém. O commit novo segue o padrão (dados em `model.ts`, i18n, regra única `stayValue`, HTML acessível). A operação é rastreável (CloudWatch, `GET /ligacoes`, `/eventos`, `sha` no `/health`), e a CI dos três repos tem lint, testes e build. Contra: IP confiado ao cliente, limitador em memória, dois mecanismos de escalonamento em paralelo, falha silenciosa quando o segredo diverge, `MobileWebDemoPage.tsx` com ~1.230 linhas, `useTrip.ts` com 1.549, duas rotas para a mesma demo e um README que contradiz a evidência sobre o modelo de voz |
| H3 | Impacto | 7 | Mantém, com mais folga. Números com fonte (IER 2025/SETCESP: 5h09 e 11h40; CNTA: 91% sem estadia; Lei 11.442/ANTT), a conta de R$ por entrega e por frota, o OCOREN para o TMS, e agora relatos de dois recebedores reais no interior de SP, com esperas de dias e a mesma causa apontada (falta de planejamento da chegada). Não vai a 8: são relatos sem medição, sem piloto, e a home afirma como fato ("A causa é a falta de aviso.") o que o registro chama de leitura do time |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura, as fontes e agora um gancho forte ("até 10 dias"), e a cena das ligações 53 e 54 está pronta para gravar. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e uma ligação real registrada na versão no ar, a nota provável é 28-29/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Só literais fictícios (`+5519900000002`, `+5511900000001`, `.test`, `+5511999999999` em texto de validação, html de mock em `docs/RODAR-telas`, falso positivo no `rodar-logo.svg`). Os relatos de campo não citam empresa, pessoa nem cargo. O risco vem de `/demo/ligar` e da voz enviada à OpenAI sem declaração |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo entre motorista, recebedor e CCO. A seção nova reforça (recebedores de carga). Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos da rodada anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts:62,216,292,446` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). Todos são placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem separação do que é de terceiros (3 RISCOS).
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, README completo em backend, web e mobile. Prazo: 1d0h.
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

Faltam cerca de 24 horas. Nesta ordem, só o que evita a desclassificação e sobe H1 e H3:

1. **Vídeo de até 3 min, com o link no painel e nos READMEs de backend, web e mobile.** Roteiro para um júri sem ninguém de logística: uma frase sobre o caminhão parado na doca ("11h40 em média num CD de SP, e até 10 dias no pior caso que ouvimos em Itu"), um segundo da fonte, o tour com a ligação tocando no celular, o recebedor dizendo a doca, o agente repetindo e desligando no "até mais", e o fecho na estadia em R$ e no registro.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota vira zero.
2. **Antes de gravar, uma ligação real pela demo pública, na versão no ar (`51ae3c5`), registrada em `evidence/demo-ao-vivo-2026-11-29.md`.** Façam o tour em aba anônima em `rodar-web-beta.vercel.app/demo`, com uma ligação que informe a doca. Anotem o `sha`, a doca, a previsão, a despedida e o tempo até cair. Se a voz ficar muda, confiram primeiro o `AUTH_SEGREDO` comum a api e worker.
   - Ganho: **H1 7→8 = +1**, e evita gravar sobre uma voz muda.
3. **Antes de gravar, um único commit no web; depois de gravar, um commit de documentação por repo, e então parar.** No web: o link "Demo do app mobile" de volta para `/mobile-web` ou `DEMO_ENTRY`, e o cartão "A causa é a falta de aviso." trocado por algo fiel ao relato. No backend: link de `evidence/demo-ao-vivo-2026-11-29.md` em "Ver sem instalar nada", OpenAI GPT-Live e trunk SIP em "Serviços externos", `/demo/*` em "Simulado". Na operação: saldo e alarme de gasto na chave OpenAI, e trunk esvaziado em produção ou login real em `/demo/ligar`.
   - Ganho: evita **H1 7→6 (−1)** se o jurado parar no `/login`, protege o **H3 7** de um jurado cético, leva **X6 RISCO→OK** e protege H2 8 durante o congelamento (X8).

## Observações

- Os relatos de campo são o melhor gancho que o projeto tem para o vídeo e para a final ("até 10 dias"). Usem como cena de abertura, mas digam "relatos" em voz alta: o júri de dados pune número sem método. O passo que o próprio registro propõe (plano Começo rápido, 4 semanas, espera medida pelo GPS) é o que levaria H3 a 8-9 na final de 12/12, que zera a nota.
- Cada push dispara deploy. Este foi às 23h45 de 29/11. Gravem o vídeo sobre um commit com CI verde e não mexam em `/home`, `/demo` e `MobileWebDemoPage` depois disso.
- Exponham no `/health` qual modelo de voz está ativo (Gemini ou reserva), para que a ida da voz à OpenAI apareça na demo e não só no log.
- Documentem no `infra/README.md` como desligar tour, ligação e reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar` em backend, web e mobile: os três STATUS estão atrás da HEAD.
