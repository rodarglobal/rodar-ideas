# Judge: RODAR (projeto), 2026-11-30 09:29

Gatilho: push na main de rodar-backend 957486d por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 957486d, rodar-web 9e47bef, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam cerca de 14h30 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-0834](judge-20261130-0834.md), 24/40): **a nota não muda.**
- **backend `617bcd6` → `957486d`** (`9f5a458` + merge, 4 arquivos, +40/−13): o `voice-agent` passa de 0,5 vCPU / 1 GB para 2 vCPU / 4 GB (o commit diz que a revisão 25 já está no ar e que o Terraform foi alinhado a ela). O worker espera até 60 s pelo processo de conversa (`VOZ_INIT_PROCESSO_S`), e a consulta de cota do LiveKit Inference cai para 2 s e roda em paralelo com `ctx.connect()`. Entraram 2 testes novos. O `repos/rodar-backend/score.md` foi refeito às 09h28 sobre `957486d` e mantém **16/20** (H1 7, H2 9). Aceito: é do mesmo commit da HEAD.
- **O diagnóstico mudou.** A mensagem do commit diz que a voz não começava porque, com 0,5 vCPU, os processos eram mortos e recriados sem parar e a CPU ficava em 100%. Então o silêncio não vinha só da falta de crédito. A mensagem fala em "troca para o GPT-Live", mas não diz se alguém recarregou o saldo. É uma causa real corrigida, mas **não há prova ao vivo**, e por isso H1 fica em 6.
- **web `9e47bef`**, **mobile `97a5802`** e **keycloak `de1817a`**: sem commit novo. Mantêm 16, 14 e 10, como na rodada das 08h34.

**Conferido às 09h30 (-03):**
- `/health` no CloudFront: `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "617bcd6"`**. O deploy de `957486d` ainda não tinha subido. Na Vercel, `/demo` responde 200.
- Nenhum README tem o link do vídeo. Os quatro continuam com o comentário "incluir a linha aqui antes de 30/11" (backend l.44, web l.39, mobile l.38) ou sem nada (keycloak).
- `HomeNav.tsx:36` continua apontando para `APP_ROUTES.mobileDemo`, que passa por `/login`. `home.ts:194` continua com "A causa é a falta de aviso.".
- Não abri o tour nem fiz ligação: gastaria crédito e discaria para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 14h30.** Os quatro READMEs estão sem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**. Pelo item 7.3, o vídeo também é o plano B se a demo cair.
- **H1: a voz ao vivo segue sem prova.** O `957486d` ataca uma causa concreta de voz muda (o worker sem CPU), mas desde `9e38349` nenhuma sessão real passou pelo código no ar. Ninguém registrou se as duas fontes (LiveKit Inference 429 e OpenAI `credit_balance_exhausted`, em `1ac98d2`) voltaram a ter saldo. Hoje o jurado pode abrir o tour e ver "sem crédito" ou não ouvir nada. *Precisa de humano.*
- **H1, deploy: a CPU nova pode se perder.** O `/health` ainda mostra `617bcd6`. Se a CI criar a nova task definition a partir de uma revisão anterior à 25, o `voice-agent` volta a 0,5 vCPU e a voz volta a ficar muda. Conferir 2048/4096 na revisão que subir (`aws ecs describe-task-definition`).
- **RISCO X6 alto, em produção, sem mudança:** `/demo/ligar` disca para qualquer celular brasileiro com um token de `/auth/sso`, que não pede senha. A voz de quem atende vai à OpenAI sem declaração em "Serviços externos". A recarga de crédito reabre esse caminho, então teto de gasto e trunk restrito têm de vir junto.
- **H2, defeitos no backend (do score do repo):** o filtro `_FalhaDoProvedor` está no logger `livekit.agents`, que não vê registros propagados de loggers filhos. O `create_task(avisar())` não guarda referência. A `Task` `modelo` fica sem ser aguardada se `/voice/context` falhar. Um teste lê `_initialize_process_timeout`, que é atributo privado. Nada disso derruba a demo, e não vale mexer no código de voz hoje sem prova ao vivo.
- **Atrito no web (sem mudança):** "Demo do app mobile", no menu da home, leva a `/login` para quem não tem sessão. E "A causa é a falta de aviso." afirma como fato o que `evidence/validacao-campo.md` chama de "na nossa leitura".
- **Declaração contraditória no README do backend (sem mudança):** o texto fala ora em Gemini Live, ora em OpenAI. Faltam a OpenAI GPT-Live e o trunk SIP em "Serviços externos" e o `/demo/*` em "Simulado / pré-existente". A contagem de testes (483) está velha.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e`/`ba5c80f` e não cita o gateway assinado, o aviso de voz indisponível nem a máquina de 2 vCPU. `repos/rodar-web/STATUS.md` para em `033c898`, e `repos/rodar-mobile/STATUS.md` em `7cc5f45`. Nenhum item marcado **Ok** falta no código.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 957486d (no ar ainda `617bcd6`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (30/11 09h28, mesmo commit da HEAD) |
| rodar-web | 9e47bef | 8 | 8 | **16** | O `score.md` é de `27b37b4`. O diff até `9e47bef` foi conferido na rodada das 08h34. Mantido |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, com mais de 1 dia. Até a HEAD só o README mudou |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem `score.md` e sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar (Vercel 200, `/health` todo `true`), "Ver a demo" entra sem login, e há provas de voz real: o e2e 20/20 no celular e as ligações 53 e 54 pela demo pública ("Doca 1 daqui 20 minutos"). O `957486d` corrige uma causa real de voz muda, mas ainda não está no ar, e ninguém provou saldo nem uma sessão de voz nova. O jurado que abrir `/demo` agora tende a ver o aviso de voz indisponível e o tour em texto. O caminho feliz em texto funciona de ponta a ponta, e a falha é tratada, o que segura o 6. Com uma ligação registrada em `957486d`, sobe para 7-8 |
| H2 | Implementação técnica | 8 | Mantém. A mudança é pequena e configurável (dois `Field` com limites), está alinhada com o Terraform e tem 2 testes. A consulta de cota em paralelo é uma boa escolha. A operação é rastreável (`sha` no `/health`, CloudWatch, `GET /ligacoes`), e a CI dos três repos tem lint, testes e build. Contra: filtro de log, tasks sem referência ou sem `await`, teste em atributo privado, IP de `X-Forwarded-For[0]`, limitador em memória, `MobileWebDemoPage.tsx` com ~1.235 linhas, `useTrip.ts` com 1.549 e o README contraditório sobre o modelo de voz |
| H3 | Impacto | 7 | Mantém. Números com fonte (IER 2025/SETCESP: 5h09 e 11h40; CNTA: 91% sem estadia; Lei 11.442/ANTT), a conta de R$ por entrega e por frota, o OCOREN para o TMS e relatos de dois recebedores no interior de SP (até 2 e até 10 dias). Não chega a 8 porque os relatos não têm medição nem piloto, e a home afirma "A causa é a falta de aviso." além do que o registro sustenta |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home tem o gancho ("até 10 dias") e as fontes, e a cena das ligações 53 e 54 está pronta. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **só se o vídeo for submetido** (X7). Com vídeo e voz provada ao vivo, a nota provável é 28-29/40. Sem vídeo, o projeto é desclassificado e fica com 0 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK, com ressalva do script | O script não conseguiu consultar a API do GitHub (limite ou rede). Os clones vieram de repositórios públicos. Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` e `carlos@rotasul.test` (`seed.py:36`), a mensagem de exemplo em `demo.py:128`, `+5511999999999` em `dispatch.ts`, o HTML de mock em `docs/RODAR-telas` e um falso positivo no `rodar-logo.svg`. O risco vem do `/demo/ligar` aberto e da voz de terceiros enviada à OpenAI sem declaração |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Todo push faz deploy. De 01/12 a 12/12, nada de push, merge ou redeploy pelo git. Crédito, teto, trunk e CPU só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia e o fluxo entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 15 RISCOS**.
- Nos quatro repos: X1 OK, X3 LICENSE OK, X7/X8 com main em dia com o remote, nenhum `.env` e nenhum padrão de credencial versionado. X4 deu RISCO nos quatro porque a API do GitHub não respondeu (4 RISCOS).
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend, no web e no keycloak. Todos são placeholders ou falso positivo (3 RISCOS).
- No keycloak faltam a seção de dependências, o link da demo e a separação do que é de terceiros (3 RISCOS).
- Prazo: faltam 14h30 (1 RISCO).
- O README de backend, web e mobile está completo em execução, dependências, demo HTTPS, simulado e terceiros.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links. Do jeito que está, ele tira nota de quem o abrir |
| S4 | Demo HTTPS no ar | **OK com ressalva**: Vercel (200) e CloudFront (`/health` todo `true`, ainda `617bcd6`). A voz ao vivo não está provada. No painel, usem `rodar-web-beta.vercel.app/home`. Precisa de humano: abrir em aba anônima depois do deploy e manter no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 14h30. Só o que evita a desclassificação e sobe H1 e H3, nesta ordem:

1. **Vídeo de até 3 min, com o link no painel e nos READMEs de backend, web e mobile.** Comecem a editar agora com a gravação das ligações 53 e 54 e o tour, sem esperar a voz voltar. Roteiro para um júri sem ninguém de logística:
   - uma frase sobre o caminhão parado na doca ("11h40 em média num CD de SP, e até 10 dias no pior caso que ouvimos em Itu") e um segundo mostrando a fonte;
   - o tour com a ligação tocando: o recebedor diz a doca, o agente repete e desliga no "até mais";
   - o fecho na estadia em R$ e no registro.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em `957486d` hoje, sem commit.**
   - Esperem o `/health` mostrar `957486d` e confirmem que a revisão nova do `voice-agent` está com 2048/4096.
   - Garantam saldo na OpenAI ou no LiveKit Inference, com alarme e teto de gasto até 12/12. No mesmo passo, fechem o `/demo/ligar` pela configuração (trunk restrito ou teto global).
   - Façam um tour em aba anônima em `rodar-web-beta.vercel.app/demo` com uma ligação que informe a doca. Registrem `sha`, modelo, doca, previsão e despedida em `evidence/demo-ao-vivo-2026-11-29.md`. Se der certo, usem essa gravação no vídeo.
   - Ganho: **H1 6→8 = +2**, X6 RISCO→OK e a demo protegida durante a avaliação.
3. **Um commit por repo, só de documentação e texto, depois do vídeo, e então parar.**
   - No web: "Demo do app mobile" (`HomeNav.tsx:36`) de volta para `/mobile-web` ou `DEMO_ENTRY`, e "A causa é a falta de aviso." (`home.ts:194`) trocado por algo fiel ao relato, como "A causa: ninguém sabe quando o caminhão chega".
   - No backend: link do vídeo (l.44) e da evidência (l.38), OpenAI GPT-Live e trunk SIP em "Serviços externos", um só modelo de voz no texto, `/demo/*` em "Simulado" e a contagem de testes atualizada.
   - Link do vídeo também no web (l.39) e no mobile (l.38).
   - Ganho: **S5 RISCO→OK** nos READMEs. Evita **H1 −1** se o jurado parar no `/login`, protege **H3 7** de um jurado cético e **H2 8** da contradição no README.

## Observações

- Dois commits de voz no último dia, com 55 minutos entre eles, vão contra o "congelar a voz" da rodada anterior. Este se justifica porque a voz não começava e a mudança é pequena. Daqui em diante, só mexam se a sessão real falhar, e com a prova na mesma hora.
- O `voice-agent` com 2 vCPU / 4 GB ligado 24 h até 12/12 custa mais. Escrevam no `infra/README.md` como reduzir, desligar o tour e a ligação e trocar a reserva só pela configuração, porque de 01/12 a 12/12 não pode haver commit (X8).
- Gravem o vídeo sobre um commit com CI verde. Depois disso, não mexam em `/home`, `/demo` nem em `MobileWebDemoPage`.
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Isso não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Os relatos de campo são o melhor gancho para o vídeo e para a final. Chamem de "relatos" em voz alta: um júri de dados pune número sem método. Uma rota medida antes e depois é o que levaria H3 a 8-9 na final de 12/12, que zera a nota.
- Rodem `/registrar` em backend, web e mobile. Os três STATUS estão atrás da HEAD, e a explicação da CPU ("a voz sumia porque o worker reiniciava") deve ir para o `decisoes.md` do backend.
