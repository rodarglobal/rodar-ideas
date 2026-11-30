# Judge: RODAR (projeto), 2026-11-30 09:39

Gatilho: push na main de rodar-web 5a27acd por lucaslco1.
Repositórios avaliados (clonados em ../): rodar-backend 957486d, rodar-web 5a27acd, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam cerca de 14h20 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-0929](judge-20261130-0929.md), 24/40): **sobe 1 ponto, em H3 (7→8).**
- **web `9e47bef` → `5a27acd`** (merge de `feat/ocoren-e-ajustes`, 9 commits). O `repos/rodar-web/score.md` foi refeito às 09h37 sobre `5a27acd` e mantém **16/20** (H1 8, H2 8). Aceito, porque é do mesmo commit da HEAD. Conferi no clone:
  - **Entrada sem login** (`6f1fa81`): sem sessão, `RequireSession` agora manda para `DEMO_ENTRY` (`router.tsx:35`). O link "Demo do app mobile" (`HomeNav.tsx:36`) não cai mais no `/login`. **O alerta herdado foi fechado.**
  - **Cartão "Em campo"** (`5869523`): agora diz "A causa apontada: falta de aviso." (`home.ts:194`). O exagero apontado nas duas rodadas anteriores foi fechado.
  - **Cena de abertura** (`cad5a0f`): o painel abre com uma carreta de 30 t parada há 11h20 e R$ 525 de estadia na tela.
  - **OCOREN na página da viagem** (`60dc035` e seguintes): prévia e download do EDI. Na Demo ele é gerado no navegador, e no modo API vem do backend.
- **backend `957486d` agora está no ar.** Às 09h40, o `/health` responde `sha: "957486d"`, com `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`. O score do repo (16/20) é do mesmo commit. Seguem sem prova a sessão de voz real, o saldo das fontes de voz e os 2048/4096 na revisão que subiu.
- **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 14 e 10.

**Conferido às 09h40 (-03):** a Vercel responde 200 em `/demo` e `/mobile-web`, e o `/health` mostra `957486d`. Nenhum README tem o link do vídeo: backend l.44 e web l.39 ainda têm o comentário "incluir a linha aqui antes de 30/11", e o mobile e o keycloak não têm nada. O README do backend ainda fala de Gemini Live em l.28, 62, 74, 338 e 461, e de GPT-Live em l.448. Não abri o tour nem fiz ligação, porque gastaria crédito e discaria para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 14h20.** Nenhum dos quatro READMEs tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam (o do mobile é em modo Mock). Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1: a voz ao vivo segue sem prova.** O `957486d` já está no ar, mas desde `9e38349` nenhuma sessão real passou pelo código publicado. Ninguém registrou se o LiveKit Inference e a OpenAI voltaram a ter saldo, nem se o `voice-agent` ficou com 2048/4096 na revisão que subiu. Hoje o jurado pode abrir o tour e ver o aviso "voz indisponível". *Precisa de humano.*
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. A voz de quem atende vai à OpenAI sem declaração em "Serviços externos". Recarregar o crédito reabre esse caminho, então o teto de gasto e o trunk restrito têm de vir junto.
- **O que o vídeo mostra mudou nesta madrugada:** a cena de abertura, a entrada sem login, os cartões da home e o OCOREN. Gravem sobre `5a27acd` em produção. Depois disso, nada de push em `/home`, `/demo`, `/dashboard` ou `MobileWebDemoPage`.
- **OCOREN no modo API sem conferência contra o backend publicado.** O contrato (`/edi/parceiros`, `/rotas/:id/ocoren`, cp1252) só tem teste do lado do cliente. No vídeo, mostrem a versão da Demo ou testem antes o modo API.
- **O README do backend se contradiz (sem mudança):** o texto fala ora em Gemini Live, ora em GPT-Live. Faltam a OpenAI e o trunk SIP em "Serviços externos" e o `/demo/*` em "Simulado / pré-existente".
- **H2, defeitos no backend (do score do repo):** o filtro `_FalhaDoProvedor` não pega o que vem dos loggers filhos, o `create_task(avisar())` fica sem referência, a `Task` `modelo` não é aguardada se `/voice/context` falhar, e um teste lê um atributo privado. Nada disso derruba a demo, e não vale mexer no código de voz hoje sem prova ao vivo.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para em `033c898` (ainda dá o link do menu como "Não commitado" e conta 146 testes, quando são 184). `repos/rodar-backend/STATUS.md` não cita o gateway assinado, o aviso de voz indisponível nem a máquina de 2 vCPU. `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Nenhum item marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 957486d (no ar) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (30/11 09h28, mesmo commit da HEAD) |
| rodar-web | 5a27acd | 8 | 8 | **16** | `repos/rodar-web/score.md` (30/11 09h37, mesmo commit da HEAD, versão do working tree) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e` e tem mais de 1 dia. Até a HEAD só o README mudou, e o link da demo agora é o da Vercel (200) |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Não tem `score.md` nem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar, e o `957486d` já foi publicado. Na demo pública, nenhum link cai mais no login, o painel abre com a estadia em R$ e a falta de voz aparece como aviso. Há provas antigas de voz real: o e2e 20/20 no celular e as ligações 53 e 54 ("Doca 1 daqui 20 minutos"). Só que a voz é o diferencial do produto, e nenhuma sessão real passou pelo código publicado desde `9e38349`. O jurado que testar a voz hoje tende a ver "voz indisponível". O caminho em texto, de ponta a ponta e com falha tratada, segura o 6. Com uma ligação registrada em `957486d`, sobe para 7-8 |
| H2 | Implementação técnica | 8 | Mantém. `features/edi` é um módulo limpo: modelo puro, 9 testes, leitura byte a byte para o layout de posições fixas e erros mapeados. O roteamento com `signedOut` tem e2e. A CI dos três repos roda lint, testes e build, e o web passa 184/184. Há integrações não triviais bem usadas: LiveKit, SIP, SSE, Google Routes e EDI. Pesam contra o filtro de log, as tasks sem referência, o IP de `X-Forwarded-For[0]`, o `MobileWebDemoPage.tsx` com 1.237 linhas, o contrato OCOREN sem teste contra o backend e o README do backend contraditório |
| H3 | Impacto | 8 | Sobe de 7. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ por entrega e por frota e relatos de recebedores em Sorocaba e Itu. Os dois motivos do 7 que dependiam do produto foram fechados: a home não afirma mais a causa como fato, e o que o ADR-0001 diz que vendemos (a integração com o TMS) aparece na demo, com o OCOREN na página da viagem como prova da espera para o embarcador. O painel abre com R$ 525 de estadia, e um jurado de economia entende isso em 5 s. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. O material para ele está pronto: a cena de abertura, o gancho "até 10 dias", as ligações 53 e 54 e o OCOREN. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada ao vivo, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado e fica com 0 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e em 26/11 (keycloak). Repos criados em 22/11 e 26/11 |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | O script confirmou que os quatro são públicos e não são fork. Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` e `carlos@rotasul.test` (`seed.py:36`), o exemplo em `demo.py:128`, `+5511999999999` em `dispatch.ts`, o HTML de mock em `docs/RODAR-telas` e um falso positivo no `rodar-logo.svg`. O OCOREN da Demo usa nomes e NF fictícios. O risco vem do `/demo/ligar` aberto e da voz de terceiros enviada à OpenAI sem declaração |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Todo push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Crédito, teto, trunk e CPU só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo de informação entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 11 RISCOS**.
- Nos quatro repos estão OK: X1, X3 (LICENSE), X4 (público, não é fork), X7/X8 (main em dia com o remote), nenhum `.env` e nenhum padrão de credencial versionado.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Há possíveis telefones no backend, no web e no keycloak. Todos são placeholder ou falso positivo (3 RISCOS).
- No keycloak faltam a seção de dependências, o link da demo e a separação do que é de terceiros (3 RISCOS).
- Prazo: faltam 14h20 (1 RISCO).
- Os READMEs de backend, web e mobile estão completos em execução, dependências, demo HTTPS, simulado e terceiros.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro e vira R$ de estadia." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links. Do jeito que está, ele tira nota de quem o abrir |
| S4 | Demo HTTPS no ar | **OK com ressalva**. A Vercel responde 200, e o `/health` no CloudFront está todo `true` em `957486d`. A voz ao vivo não está provada. No painel, usem `rodar-web-beta.vercel.app/home`. Precisa de humano: abrir em aba anônima e manter no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 14h20. Só entra o que evita a desclassificação e sobe H1 e H3, nesta ordem:

1. **Vídeo de até 3 min sobre `5a27acd` em produção, com o link no painel e nos READMEs de backend (l.44), web (l.39) e mobile.** Comecem a editar agora. Não esperem a voz voltar: usem as ligações 53 e 54 se a sessão nova não sair. Roteiro para um júri sem ninguém de logística:
   - Uma frase sobre o caminhão parado na doca ("11h40 em média num CD de SP, até 10 dias no pior relato que ouvimos em Itu"), com a fonte na tela.
   - A abertura do painel em `/demo`, com a carreta acima da franquia e os R$ 525.
   - A ligação ao recebedor: ele diz a doca, o agente repete e desliga no "até mais".
   - O fecho no OCOREN, a prova da espera que vai para o TMS e para o embarcador.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em `957486d` hoje, sem commit.**
   - Confiram que a revisão do `voice-agent` que está no ar tem 2048/4096.
   - Garantam saldo na OpenAI ou no LiveKit Inference, com alarme e teto de gasto até 12/12. No mesmo passo, fechem o `/demo/ligar` pela configuração, com trunk restrito ou teto global.
   - Façam um tour em aba anônima com uma ligação que informe a doca. Registrem `sha`, modelo, doca, previsão e despedida em `evidence/`. Se der certo, usem essa gravação no vídeo.
   - Ganho: **H1 6→8 = +2**, X6 RISCO→OK e a demo protegida durante a avaliação.
3. **Um commit por repo, só de documentação, depois do vídeo e antes das 23h59. Depois disso, parar.**
   - No backend: um só modelo de voz no texto (Gemini Live ou GPT-Live, como está de fato), OpenAI e trunk SIP em "Serviços externos" e `/demo/*` em "Simulado".
   - Link do vídeo nos três READMEs.
   - Ganho: **S5 RISCO→OK** nos READMEs. Protege **H2 8** da contradição e **H3 8** da pergunta "para onde vai a voz do recebedor?".

## Observações

- Este ciclo do web foi o certo para o último dia: ele resolveu atritos que o júri veria (o login e o texto da home) e acrescentou a integração que o ADR-0001 diz que vendemos. A partir de agora, todo commit novo em `/home`, `/demo` ou `/dashboard` muda o que o vídeo mostra. Congelem o web até gravar.
- O `voice-agent` com 2 vCPU / 4 GB ligado 24 h até 12/12 custa mais. Escrevam no `infra/README.md`, no mesmo commit de documentação, como reduzir a máquina e desligar o tour e a ligação só pela configuração, porque de 01/12 a 12/12 não pode haver commit (X8).
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Isso não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Chamem os relatos de campo de "relatos" em voz alta, porque um júri de dados pune número sem método. Uma rota medida antes e depois é o que levaria H3 a 9 na final de 12/12. A final zera a nota da fase online.
- Rodem `/registrar` em backend, web e mobile. Os três STATUS estão atrás da HEAD. A explicação da CPU ("a voz sumia porque o worker reiniciava") vai para o `decisoes.md` do backend, e o OCOREN e a entrada sem login vão para o do web. É commit em `rodar-ideas`, e não em código.
