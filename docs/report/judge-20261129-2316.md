# Judge: RODAR (projeto), 2026-11-29 23:16

Gatilho: push na main de rodar-backend 51ae3c5 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 51ae3c5, rodar-web 033c898, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d0h (cerca de 24h43) para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2309](judge-20261129-2309.md), 25/40): **a nota não muda.** Só o backend mudou, e sem código.
- **backend `9e38349` → `51ae3c5`**: `19d6242` (docs(evidence)) e o merge. O diff é um arquivo só, `evidence/demo-ao-vivo-2026-11-29.md` (+63). O `repos/rodar-backend/score.md` foi refeito às 23h15 sobre este commit e mantém **17/20**. Aceito.
- O arquivo novo é a primeira prova pública do caminho principal: duas ligações SIP reais (53 e 54) disparadas pelo tour na Vercel contra a AWS. O recebedor disse "Doca 1 daqui 20 minutos tá livre" e "Doca 2, 5 horas". A ferramenta gravou doca e previsão com status `respondida`, e o agente se despediu e desligou ≈1,7 s e ≈1,8 s depois do "até mais". O número aparece mascarado. A prova é honesta sobre os limites: rodou em `ba5c80f` (antes do gateway assinado), a fala ao motorista ficou `entregue: false` e a voz saiu pela reserva `gpt-live-1`, porque o LiveKit Inference devolveu 429.
- **web `033c898`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 16 (score.md no mesmo commit), 14 e 10 (estimativas do judge projeto).

**Por que H1 não sobe:** o relatório anterior pediu uma ligação real **depois** do deploy de `9e38349`. A evidência é de antes. Desde as 23h10, o que o júri vê é `9e38349`, que muda o caminho de voz (HMAC `x-avisai-voz` entre o worker e a api), e nenhuma sessão passou por ele. A prova de `ba5c80f` deixa o 7 firme, mas não comprova a versão que está no ar.

**Conferido às 23h16 (-03):**
- O `/health` do CloudFront mostra `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "9e38349"`**. O deploy terminou, e `51ae3c5` só traz documentação, então a produção corresponde à main em código. `recebedor_modo` segue `"rtc"`. A ligação do tour usa `sip` pelo `/demo/ligar`.
- Na Vercel, `/home`, `/demo` e `/mobile-web` respondem 200. O link de demo do README do mobile (l.31) aponta para a Vercel. O GitHub Pages antigo continua 404, mas não está mais linkado ali.
- Os READMEs do backend (l.44), do web (l.39) e do mobile (l.38) continuam com o comentário-lembrete no lugar do vídeo. O README do backend não linka `evidence/demo-ao-vivo-2026-11-29.md`.
- Não abri tour, não fiz ligação e não rodei a suíte: isso gasta crédito, disca para telefone real, e esta CI não tem Postgres.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 24h43.** Nenhum README tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é desclassificado. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1: nenhuma sessão de voz passou por `9e38349`, a versão no ar.** O gateway assinado é tudo ou nada. Se api e voice-agent não lerem o mesmo `AUTH_SEGREDO`, toda chamada do worker volta 401 e o agente fica mudo, sem contexto e sem ferramentas. Na AWS os dois leem o mesmo segredo e `auth_obrigatoria=true`, então o risco é baixo, mas falta provar. Uma ligação igual à 53 resolve.
- **RISCO de H1 na avaliação e de custo:** o LiveKit Inference está sem crédito (429), então toda a voz durante a avaliação depende do saldo da chave OpenAI (`gpt-live-1`). Não há teto global no `/demo/tour` nem no `/demo/ligar`, o IP vem de `X-Forwarded-For[0]` e o limitador fica em memória. Se o saldo acabar entre 01/12 e 12/12, a demo fica muda e não dá para corrigir por commit (X8). Alarme de gasto: precisa de humano.
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. A voz de quem atende vai à OpenAI, e isso não está declarado.
- **Declaração contradita pela própria evidência:** a evidência nova mostra a voz da demo saindo em `gpt-live-1` na OpenAI, mas o README do backend fala só em Gemini Live (l.28, 62, 74, 77, 131, 338, 340 e 461). "Serviços externos" (l.76) não cita a OpenAI Realtime/GPT-Live, e o trunk SIP e `/demo/*` não aparecem em "Simulado / pré-existente". Um jurado de dados/ML que leia os dois vai notar.
- **A melhor prova de H1 está escondida:** o "Ver sem instalar nada" do backend (l.38) e o do mobile (l.32) apontam para `evidence/validacao.md`, não para `evidence/demo-ao-vivo-2026-11-29.md`.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e` e ainda diz que a ligação ao recebedor "nunca é atendida de verdade", o que as ligações 53 e 54 desmentem. `repos/rodar-web/STATUS.md` para em `3c494bb`, e `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 51ae3c5 (no ar `9e38349`) | 8 | 9 | **17** | `repos/rodar-backend/score.md` (29/11 23h15, mesmo commit da HEAD) |
| rodar-web | 033c898 | 8 | 8 | **16** | `repos/rodar-web/score.md` (29/11 22h46, mesmo commit da HEAD) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` de 13/20 é de `cd9f62e` (28/11 12h33, com mais de 1 dia), e a diferença até a HEAD é README, incluindo a troca do link 404 pela Vercel. Conferi o link: 200 |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem `score.md` e sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém, agora firme. Web e API estão no ar (`/health` todo `true` em `9e38349`, Vercel 200), `/demo` entra sem login, e há duas provas de voz real: o e2e 20/20 no celular (mobile) e as ligações 53 e 54 pela demo pública, com doca e previsão registradas e queda em menos de 2 s depois do "até mais" (`evidence/demo-ao-vivo-2026-11-29.md`). Não vai a 8 porque a prova é de `ba5c80f`, e a versão no ar trocou o caminho de voz sem nenhuma sessão real. Também pesam a voz dependendo de um modelo reserva por falta de crédito e a fala ao motorista não entregue no tour. Se o júri pegar a voz muda, cai para 5 |
| H2 | Implementação técnica | 8 | Mantém, porque não houve código novo. A evidência mostra que a operação é rastreável: o registro inteiro saiu do CloudWatch, de `GET /ligacoes` e de `/eventos`, com o `sha` nas task definitions. Contra: IP confiado ao cliente, limitador em memória, dois mecanismos de escalonamento em paralelo, falha silenciosa quando o segredo diverge, `MobileWebDemoPage.tsx` com 1.230 linhas, `useTrip.ts` com 1.549, e README que contradiz a evidência sobre o modelo de voz |
| H3 | Impacto | 7 | Mantém. A home traz os números com fonte (IER 2025/SETCESP: 5h09 de espera média e 11h40 em CD na Grande SP; CNTA: 91% não recebem a estadia; Lei 11.442, ANTT), a conta de R$ 525 por entrega e R$ 113 mil por mês numa frota de 50, e o OCOREN para o TMS. A cena "Doca 1 daqui 20 minutos" mostra o fluxo de informação recebedor → registro → CCO, que é o centro da trilha. Não vai a 8: o benefício é estimado, sem transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem a frase de abertura e as fontes, e agora há uma cena pronta e comprovada para o vídeo (ligações 53 e 54). Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e uma ligação real em `9e38349` registrada, a nota provável é 28-29/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Literais fictícios (`+5519900000002`, `+5511900000001`, `.test`, `+5511999999999` em texto de validação, CPF zerado num html de `docs/RODAR-telas`, falso positivo no `rodar-logo.svg`). A evidência mascara o número real. O risco vem do comportamento de `/demo/ligar` e da ida não declarada da voz à OpenAI |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Para desligar algo, só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo motorista → recebedor → CCO, fontes de logística. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**, os mesmos da rodada anterior.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts:62,216,292,446` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). Todos são placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem separação do que é de terceiros (3 RISCOS).
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, README completo em backend, web e mobile. Prazo OK.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK**: Vercel (200) e CloudFront (`/health` todo `true`, `9e38349`). No painel, usem `rodar-web-beta.vercel.app/home`. Precisa de humano: abrir em aba anônima e manter no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam menos de 25 horas. Nesta ordem, só o que evita a desclassificação e sobe H1 e H3:

1. **Uma ligação real em `9e38349`, registrada no mesmo arquivo de evidência, antes de gravar.** Repitam o tour de 22:55 em aba anônima em `rodar-web-beta.vercel.app/demo`. Uma ligação com doca basta, e se der, outra só com "alô, tchau", que deve terminar em `nao_atendida`. Anotem o `sha`, a doca e a previsão, a despedida e o tempo até cair. Se a voz ficar muda, confiram primeiro o `AUTH_SEGREDO` comum a api e worker.
   - Ganho: **H1 7→8 = +1**, e evita gravar o vídeo sobre uma voz muda.
2. **Vídeo de até 3 min, gravado logo depois, com o link no painel e nas l.44/39/38 dos READMEs.** Roteiro para um júri sem ninguém de logística: uma frase sobre o caminhão parado na doca ("11h40 num CD, e 9 em cada 10 não recebem pela espera"), um segundo da fonte, o tour com a ligação tocando no celular, o recebedor dizendo a doca, o AvisAI repetindo e desligando no "até mais", e fecho na estadia em R$ e no registro da tentativa.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota vira zero. Se o item 1 falhar e não houver correção até a tarde de 30/11, gravem mesmo assim com o que estiver no ar.
3. **Depois de gravar, um único commit de documentação por repo e então parar.** No backend: link do vídeo; link de `evidence/demo-ao-vivo-2026-11-29.md` na l.38 (e no mobile, l.32); OpenAI GPT-Live em "Serviços externos" e nas l.28, 62 e 131; `/demo/*` e o trunk SIP em "Simulado". Na operação: saldo e alarme de gasto na chave OpenAI, e trunk esvaziado em produção ou login real em `/demo/ligar`.
   - Ganho: **X6 RISCO→OK**, e protege H1 7-8 e H2 8 durante os 12 dias de congelamento (X8).

## Observações

- A evidência nova é a coisa mais útil para a nota que o projeto produziu hoje: dá para conferir, é honesta sobre os limites e já é a cena central do vídeo.
- Exponham no `/health` qual modelo de voz está ativo (Gemini ou reserva). Assim, a ida da voz à OpenAI aparece na demo e não só no log.
- Documentem no `infra/README.md` como desligar tour, ligação e reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Isso não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar` em backend, web e mobile: os três STATUS estão atrás da HEAD.
