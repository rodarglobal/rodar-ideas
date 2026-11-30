# Judge: RODAR (projeto), 2026-11-30 08:34

Gatilho: push na main de rodar-backend 617bcd6 por HenryFacens.
Repositórios avaliados: rodar-backend 617bcd6, rodar-web 9e47bef, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam cerca de 15h25 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261129-2347](judge-20261129-2347.md), 25/40): **cai 1 ponto, em H1.**
- **backend `51ae3c5` → `617bcd6`** (`1ac98d2` + merge): quando a sessão de voz fecha com erro, o agente publica `rodar.voz_indisponivel` (`sem_credito` ou `erro`) e sai da sala, nos três modos (motorista/recebedor, tour, demo ao vivo), com 4 testes novos. O próprio commit registra que **as duas fontes de voz estão sem saldo**: LiveKit Inference (429) e a reserva OpenAI (`credit_balance_exhausted`). O `repos/rodar-backend/score.md` foi refeito às 08h33 sobre `617bcd6` e dá **16/20** (H1 8→7). Aceito.
- **web `27b37b4` → `9e47bef`** (`45570d7` + merge): a Demo lê o atributo e mostra "O serviço de voz do AvisAI está sem crédito agora. O tour segue em texto." no tour e na cabine da voz ao vivo, em pt-BR e en, com um teste de `agentVoiceFailure`. O `repos/rodar-web/score.md` é de `27b37b4` (29/11 23h45). Conferi o diff (11 arquivos, +75/−12): contrato pequeno, isolado em `services/livekit/agent.ts`, mesmo padrão do resto. Mantenho **16/20** (H1 8, H2 8). Não rodei a suíte (sem `node_modules` nesta CI).
- **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 14 e 10, estimativas do judge projeto. O `score.md` do mobile é de `cd9f62e` (28/11 12h33, mais de 1 dia), e até a HEAD só mudou o README, incluindo o link da Vercel.

**O que o commit muda na mão do júri.** Antes, sem crédito, a voz ficava muda e o jurado não sabia por quê. Agora a demo avisa e segue em texto: é uma falha tratada, e isso é bom para H2. Mas o caminho que diferencia o produto (o agente falando, a ligação ao recebedor com a doca) **não funciona hoje**. Quem abrir `/demo` agora vê o aviso de "sem crédito", não o produto. É isso que derruba H1 de 7 para 6. Recarregar o saldo não exige commit e vale também no congelamento.

**Conferido às 08h34 (-03):**
- `/health` no CloudFront: `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, mas com **`sha: "51ae3c5"`**. O deploy de `617bcd6` ainda não tinha subido. Na Vercel, `/demo` responde 200.
- Nenhum README tem o link do vídeo (backend l.44, web l.39, mobile, keycloak).
- `HomeNav.tsx:36` continua com "Demo do app mobile" em `APP_ROUTES.mobileDemo` (passa por `/login`), e `home.ts:194` continua com "A causa é a falta de aviso.".
- Não abri tour nem fiz ligação: gastaria crédito que não existe e discaria para telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 15h.** Nenhum dos quatro READMEs tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1, novo e principal: a voz da demo está sem crédito nas duas fontes** (LiveKit Inference 429 e OpenAI `credit_balance_exhausted`, registrado em `1ac98d2`). Isso também impede **gravar o vídeo com voz real** hoje, a não ser que usem a cena gravada das ligações 53 e 54. Recarga sem commit, com alarme de gasto e teto até 12/12. *Precisa de humano.*
- **H1: a versão avaliada não está no ar.** O `/health` mostra `51ae3c5`. Nenhuma sessão de voz real passou pelo gateway assinado (`9e38349` em diante) nem pelo código novo do worker.
- **H2, defeito provável (do score do backend):** o `_FalhaDoProvedor` está como filtro do logger `livekit.agents`. Filtros de logger não rodam para registros propagados de loggers filhos. Se o erro vier de `livekit.plugins.openai`, a tela diz "erro" e não "sem crédito". A reserva por texto cobre parte dos casos. O `asyncio.create_task(avisar())` sem referência também pode ser coletado. Não é motivo para mexer no código de voz hoje sem prova ao vivo.
- **H1, atrito no web (sem mudança):** "Demo do app mobile", no menu da home, leva a `/login` para quem não tem sessão.
- **H3, afirmação sem lastro (sem mudança):** "A causa é a falta de aviso." (`home.ts:194`) afirma como fato o que `evidence/validacao-campo.md` chama de "na nossa leitura".
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha, e a voz de quem atende vai à OpenAI sem declaração em "Serviços externos". Recarregar o crédito reabre também esse caminho, então o teto de gasto e o trunk têm de vir juntos.
- **Declaração contradita no próprio README do backend:** linhas 28 e 62 falam só em Gemini Live, e as linhas 448, 462, 471 e a do `/demo/tour` citam a OpenAI. Faltam OpenAI GPT-Live e o trunk SIP em "Serviços externos", e `/demo/*` em "Simulado / pré-existente". `evidence/demo-ao-vivo-2026-11-29.md` continua sem link no "Ver sem instalar nada".
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e`/`ba5c80f` (não cita o gateway assinado nem o aviso de voz indisponível, e diz que a voz "depende da reserva", que também acabou). `repos/rodar-web/STATUS.md` para em `033c898`, e `repos/rodar-mobile/STATUS.md` em `7cc5f45`. Nada marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 617bcd6 (no ar ainda `51ae3c5`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (30/11 08h33, mesmo commit da HEAD) |
| rodar-web | 9e47bef | 8 | 8 | **16** | `repos/rodar-web/score.md` é de `27b37b4`. Conferi o diff até `9e47bef` aqui: aviso de voz indisponível, com teste. Mantido |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` de 13/20 é de `cd9f62e` (mais de 1 dia). Só README mudou até a HEAD |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem `score.md` e sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Cai 1. Web e API estão no ar (Vercel 200, `/health` todo `true`), "Ver a demo" entra sem login, e há provas de voz real: o e2e 20/20 no celular e as ligações 53 e 54 pela demo pública ("Doca 1 daqui 20 minutos"). Mas o commit avaliado admite que as duas fontes de voz estão sem saldo: hoje o júri recebe o aviso "sem crédito" e o tour em texto, não o agente falando nem a ligação ao recebedor. O caminho feliz em texto segue de ponta a ponta, e a falha agora é tratada, o que segura o 6. A versão no ar ainda é `51ae3c5`, e nenhuma sessão passou pelo HMAC. Com a recarga e uma ligação registrada em `617bcd6`, volta a 7-8 |
| H2 | Implementação técnica | 8 | Mantém. Os dois commits novos são bem feitos: um ponto único `_sessao_de_voz` para os três modos, um atributo de sala como contrato entre worker e tela, mensagens em i18n, 4 testes no backend e 1 no web. A operação é rastreável (`sha` no `/health`, CloudWatch, `GET /ligacoes`), e a CI dos três repos tem lint, testes e build. Contra: filtro de log que provavelmente não vê os loggers filhos, task sem referência, IP de `X-Forwarded-For[0]`, limitador em memória, dois escalonamentos em paralelo, `MobileWebDemoPage.tsx` com ~1.235 linhas, `useTrip.ts` com 1.549 e um README que se contradiz sobre o modelo de voz |
| H3 | Impacto | 7 | Mantém. Números com fonte (IER 2025/SETCESP: 5h09 e 11h40; CNTA: 91% sem estadia; Lei 11.442/ANTT), a conta de R$ por entrega e por frota, o OCOREN para o TMS e os relatos de dois recebedores no interior de SP (até 2 e até 10 dias). Não vai a 8: relatos sem medição nem piloto, e a home afirma "A causa é a falta de aviso." além do que o registro sustenta |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem o gancho ("até 10 dias") e as fontes, e a cena das ligações 53 e 54 está pronta. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com vídeo e voz recarregada, a nota provável é 28-29/40. Se o júri abrir a demo sem voz e sem vídeo, fica 0 (desclassificado) |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Literais fictícios (`+5519900000002`, `+5511900000001`, `.test`, `+5511999999999` em texto de validação, html de mock em `docs/RODAR-telas`, falso positivo no `rodar-logo.svg`). O risco vem de `/demo/ligar` aberto e da voz de terceiros enviada à OpenAI sem declaração |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Crédito, teto e trunk só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, fluxo entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 11 RISCOS**.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones/CPF no backend (`.env.example:43`, `settings.py:40`, `seed.py:36,105`, `demo.py:128`), no web (`dispatch.ts:62,216,292,446` e `docs/RODAR-telas/.../04-trip-dispatch-cadastro/index.html:79`) e no keycloak (`rodar-logo.svg:1`). Todos são placeholders ou falso positivo (3 RISCOS).
- O keycloak não tem seção de dependências, link da demo nem separação do que é de terceiros (3 RISCOS).
- Prazo: faltam 15h25 (1 RISCO).
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, README completo em backend, web e mobile.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK com ressalva**: Vercel (200) e CloudFront (`/health` todo `true`, ainda `51ae3c5`). A voz está sem crédito. No painel, usem `rodar-web-beta.vercel.app/home`. Precisa de humano: abrir em aba anônima depois da recarga e manter no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 15 horas. Só o que evita a desclassificação e sobe H1 e H3, nesta ordem:

1. **Vídeo de até 3 min, com o link no painel e nos READMEs de backend, web e mobile.** Se a voz não voltar a tempo, montem com a gravação das ligações 53 e 54 e o tour em texto: não esperem a recarga para começar a editar. Roteiro para um júri sem ninguém de logística: uma frase sobre o caminhão parado na doca ("11h40 em média num CD de SP, e até 10 dias no pior caso que ouvimos em Itu"), um segundo da fonte, o tour com a ligação tocando, o recebedor dizendo a doca, o agente repetindo e desligando no "até mais", e o fecho na estadia em R$ e no registro.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem isso, a nota vira zero.
2. **Recarregar o crédito de voz hoje (OpenAI ou LiveKit Inference), com alarme e teto até 12/12, e provar uma ligação real em `617bcd6`.** Não precisa de commit. Esperem o `/health` mostrar `617bcd6`, façam o tour em aba anônima em `rodar-web-beta.vercel.app/demo` com uma ligação que informe a doca, e registrem `sha`, modelo, doca, previsão e despedida em `evidence/demo-ao-vivo-2026-11-29.md`. Junto com a recarga, fechem o `/demo/ligar` pela configuração (trunk restrito ou teto global), porque o saldo novo reabre o risco de custo e de X6.
   - Ganho: **H1 6→8 = +2** e protege a demo durante a avaliação.
3. **Um commit por repo, só de documentação e de texto, depois do vídeo, e então parar.** No web: "Demo do app mobile" (`HomeNav.tsx:36`) de volta para `/mobile-web` ou `DEMO_ENTRY`, e "A causa é a falta de aviso." trocado por algo fiel ao relato, como "A causa: ninguém sabe quando o caminhão chega". No backend: link do vídeo (l.44) e da evidência (l.38), OpenAI GPT-Live e trunk SIP em "Serviços externos", linhas 28 e 62 sem dizer que é só Gemini, `/demo/*` em "Simulado". Link do vídeo também no web (l.39) e no mobile. Não mexam no código de voz sem prova ao vivo.
   - Ganho: **S5 RISCO→OK** nos READMEs, evita **H1 −1** se o jurado parar no `/login`, protege **H3 7** de um jurado cético e **H2 8** da contradição no README.

## Observações

- O aviso "sem crédito" é melhor que o silêncio, mas o júri lê "sem crédito" como "não funciona". Se a recarga não acontecer, considerem trocar a mensagem por algo neutro pela configuração (não há como sem commit hoje; decidam antes das 23h59).
- O filtro de log do backend pode classificar a falta de crédito como "erro". Para o júri, as duas mensagens dizem que a voz caiu, então não vale um commit arriscado no último dia.
- Cada push dispara deploy. Gravem o vídeo sobre um commit com CI verde e não mexam em `/home`, `/demo` e `MobileWebDemoPage` depois disso.
- Documentem no `infra/README.md` como desligar tour, ligação e reserva só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Os relatos de campo são o melhor gancho para o vídeo e para a final. Digam "relatos" em voz alta: o júri de dados pune número sem método. Uma rota medida antes e depois é o que levaria H3 a 8-9 na final de 12/12, que zera a nota.
- Rodem `/registrar` em backend, web e mobile: os três STATUS estão atrás da HEAD.
