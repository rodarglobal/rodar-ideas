# Judge: RODAR (projeto), 2026-11-30 09:44

Gatilho: push na main de rodar-backend 933556e por lucaslco1. Repositórios avaliados: rodar-backend 933556e, rodar-web 5a27acd, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 rebaixado para ressalva) · Prazo: faltam cerca de 14h15 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-0939](judge-20261130-0939.md), 25/40): **a nota não muda, mas o risco cai.**
- **backend `957486d` → `933556e`** (merge de `fix/demo-blindagem`, 6 commits, +703/-56). O `repos/rodar-backend/score.md` foi refeito às 09h42 sobre `933556e` e mantém **16/20** (H1 7, H2 9). Aceito, porque é do mesmo commit da HEAD. Conferi no clone:
  - **README do backend sem contradição.** Gemini Live (`google/gemini-3.8-live`) é o modelo principal, e GPT-Live (`gpt-live-1`) na OpenAI é a reserva quando o LiveKit Inference responde 429 (l.62, 77-78, 469, 478). A OpenAI aparece como destino do áudio de quem atende, e `/demo/*` está em "Simulado". **O alerta herdado foi fechado.**
  - **`/demo/ligar` blindado.** Os tetos agora ficam no Postgres (por visitante e globais por hora e por dia). O IP vem do fim do `X-Forwarded-For`. A ligação se anuncia como demonstração, e a fala de quem atende não é gravada: só sai para quem pediu, pelo canal `fala_demo` com chave. **O RISCO X6 alto passa para "OK com ressalva".**
  - **Contrato com o web:** o `rodar-web@5a27acd` já consome `fala_demo` com `chave` (`demoStream.ts:10,30`, `realCall.ts:47`) e trata o 429 do tour e da ligação com mensagem em português (`tourVoice.ts:86`, `driver-app.ts:122`). Os dois lados batem.
- **web `5a27acd`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 16, 14 e 10.

**Conferido às 09h44 (-03):** a Vercel responde 200 em `/demo`. O `/health` ainda mostra **`sha: "957486d"`**, com tudo `true`, porque o deploy de `933556e` não tinha terminado. Nenhum README tem o link do vídeo: o backend ainda tem o comentário na l.44. Não abri o tour nem fiz ligação, porque gastaria crédito e discaria para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 14h15.** Nenhum dos quatro READMEs tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**.
- **Deploy com migração nova em andamento.** O `933556e` cria a tabela `uso_demo` (`20261129_uso_demo`). Se a migração falhar na AWS, `/demo/sessao`, `/demo/tour` e `/demo/ligar` respondem 500, e a porta de entrada da demo cai. Esperem o `/health` mostrar `933556e` e chamem `POST /demo/tour` uma vez. Confirmem também que a revisão nova do `voice-agent` manteve 2048/4096. *Precisa de humano.*
- **H1: a voz ao vivo segue sem prova.** Desde `9e38349` nenhuma sessão real passou pelo código publicado, e este merge mexe na ligação (prompt de abertura, canal novo, fala fora dos registros). Ninguém registrou se o LiveKit Inference ou a OpenAI têm saldo. *Precisa de humano.*
- **X6, ressalva que fica:** `/auth/sso` continua sem senha, e um visitante pode digitar o número de outra pessoa (até 3 por hora e 20 por dia no total). A ligação agora se apresenta e não grava a fala, então isso passa de risco alto a ressalva. Os tetos se ajustam pela variável de ambiente, sem commit.
- **Gravem o vídeo agora, sobre `5a27acd` (web) e `933556e` (backend), e congelem o código.** Cada merge reinicia o deploy e muda o que o vídeo mostra.
- **H2, defeitos pequenos (do score do backend):** chave e fala da demo ficam num `dict` em memória do processo, `uso_demo.trava` é um `asyncio.Lock` por processo e o ALB aceita tráfego direto (declarado). Os defeitos herdados continuam: o filtro `_FalhaDoProvedor` no logger, o `create_task(avisar())` sem referência e a `Task` `modelo` não aguardada. Com uma instância só, nada disso derruba a demo.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `ba5c80f` e não cita a máquina de 2 vCPU, os tetos no Postgres nem a fala fora dos registros. `repos/rodar-web/STATUS.md` para em `033c898`, e `repos/rodar-mobile/STATUS.md` em `7cc5f45`. Nenhum item marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 933556e (deploy pendente; no ar `957486d`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (30/11 09h42, mesmo commit da HEAD) |
| rodar-web | 5a27acd | 8 | 8 | **16** | `repos/rodar-web/score.md` (30/11 09h37, mesmo commit da HEAD) |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e` e tem mais de 1 dia. Até a HEAD só o README mudou |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Não tem `score.md` nem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar, a demo pública abre sem login, o painel abre com a estadia em R$ e a falta de voz aparece como aviso. A demo ficou mais difícil de quebrar com vários jurados ao mesmo tempo: a rota fica reservada a quem a abriu, e o segundo jurado recebe um 429 em português. Há provas antigas de voz real (o e2e 20/20 no celular e as ligações 53 e 54, "Doca 1 daqui 20 minutos"). Só que a voz é o diferencial, nenhuma sessão real passou pelo código publicado desde `9e38349`, e o deploy de agora depende de uma migração nova. O caminho em texto, de ponta a ponta e com falha tratada, segura o 6. Com um tour e uma ligação registrados em `933556e`, sobe para 7-8 |
| H2 | Implementação técnica | 8 | Mantém. A blindagem é bem feita: os tetos viram dados, o livro de uso guarda só HMAC e número mascarado, a chave usa `compare_digest` com teste negativo e a migração é encadeada. O README do backend agora é coerente sobre o modelo de voz. `features/edi` no web é limpo, com 9 testes, e a CI dos três repos roda lint, testes e build (web 184/184). Há integrações não triviais bem usadas: LiveKit, SIP, SSE, Google Routes e EDI. Pesam contra o estado da demo em memória por processo, os defeitos herdados de `voice_agent.py`, o `MobileWebDemoPage.tsx` com 1.237 linhas e o OCOREN sem teste de contrato entre os dois repos |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ por entrega e por frota e relatos de recebedores em Sorocaba e Itu. O OCOREN na página da viagem mostra a integração com o TMS, que é o que o ADR-0001 diz que vendemos. Não gravar a fala de quem atende é um bom argumento de LGPD para um júri de produto. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. O material está pronto: a cena de abertura com R$ 525, o gancho "até 10 dias", as ligações 53 e 54 e o OCOREN. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada ao vivo, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) e o `hfoletto/edi-proceda` (só referência) estão declarados |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork. Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | **OK com ressalva** (era RISCO alto) | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` e `carlos@rotasul.test` (`seed.py:36`), o exemplo de `demo.py:144`, `+5511999999999` em `dispatch.ts`, o HTML de mock em `docs/RODAR-telas` e um falso positivo no `rodar-logo.svg`. A fala de quem atende não é gravada, a ligação se anuncia como demonstração e o envio à OpenAI está declarado. Ressalva: `/auth/sso` sem senha permite digitar o número de outra pessoa, dentro do teto |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Todo push faz deploy. De 01/12 a 12/12, nada de push nem merge. Crédito, tetos e CPU só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo de informação entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 11 RISCOS**.
- Nos quatro repos estão OK: X1, X3 (LICENSE), X4 (público, não é fork), X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend, no web e no keycloak: todos são placeholder ou falso positivo (3 RISCOS).
- No keycloak faltam a seção de dependências, o link da demo e a separação do que é de terceiros (3 RISCOS).
- Prazo: faltam 14h16 (1 RISCO).
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro e vira R$ de estadia." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links. Do jeito que está, ele tira nota de quem o abrir |
| S4 | Demo HTTPS no ar | **OK com ressalva.** A Vercel responde 200 e o `/health` está todo `true`, mas ainda em `957486d`. Confirmem o deploy de `933556e` e a migração. A voz ao vivo não está provada. No painel, usem `rodar-web-beta.vercel.app/home`. Abram em aba anônima e mantenham no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 14h15. Só entra o que evita a desclassificação e sobe H1 e H3, nesta ordem:

1. **Vídeo de até 3 min, com o link no painel e nos READMEs de backend (l.44), web (l.39) e mobile.** Comecem a editar agora e não esperem a voz voltar: usem as ligações 53 e 54 se a sessão nova não sair. Roteiro para um júri sem ninguém de logística:
   - uma frase sobre o caminhão parado na doca ("11h40 em média num CD de SP, até 10 dias no pior relato que ouvimos em Itu"), com a fonte na tela;
   - a abertura do painel em `/demo`, com a carreta acima da franquia e os R$ 525;
   - a ligação ao recebedor, que se anuncia como demonstração: ele diz a doca, o agente repete e desliga;
   - o fecho no OCOREN, a prova da espera que vai para o TMS e o embarcador.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em `933556e` hoje, sem commit.** Esperem o `/health` mostrar `933556e` e confiram que `POST /demo/tour` não devolve 500 (migração) e que o `voice-agent` tem 2048/4096. Garantam saldo com alarme e teto até 12/12. Façam um tour e uma ligação para o celular de alguém do time e registrem `sha`, modelo, doca, previsão e despedida em `evidence/`. Ganho: **H1 6→8 = +2** e a demo protegida durante a avaliação.
3. **Um commit por repo, só de documentação, depois do vídeo e antes das 23h59. Depois disso, parar.** Ele leva o link do vídeo nos três READMEs e o link da prova do item 2 em "Ver sem instalar nada". Ganho: **S5 RISCO→OK** nos READMEs, e protege H1 e H2 de um deploy quebrado na véspera.

## Observações

- Este merge do backend foi o tipo certo de mudança para o último dia: fechou o risco de privacidade que o júri de produto e de dados perguntaria ("para onde vai a voz de quem atende?") e a contradição do README. A partir de agora, o código só muda se a prova do item 2 falhar.
- Se o tráfego da avaliação esgotar o teto de 20 ligações por dia, o júri recebe 429. Ajustem pela variável de ambiente na AWS, sem commit (X8), se o custo permitir.
- O `voice-agent` com 2 vCPU / 4 GB ligado 24 h até 12/12 custa mais. Deixem escrito como reduzir a máquina e desligar o tour e a ligação só pela configuração.
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Isso não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Chamem os relatos de campo de "relatos" em voz alta, porque um júri de dados pune número sem método. A final de 12/12 zera a nota online. Uma rota medida antes e depois levaria H3 a 9.
- Rodem `/registrar` em backend, web e mobile. A decisão de não gravar a fala de quem atende vai para o `decisoes.md` do backend. É commit em `rodar-ideas`, e não em código.
