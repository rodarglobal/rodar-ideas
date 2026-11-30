# Judge: RODAR (projeto), 2026-11-30 19:46

Gatilho: push na main de rodar-web 620ee7e por HenryFacens. Repositórios avaliados: rodar-backend 7c49333, rodar-web 620ee7e, rodar-mobile 0ebdc7a, rodar-keycloak b5bc736.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 4h13 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1941](judge-20261130-1941.md), 25/40): **a nota não muda.** Desde então entraram três pushes:
- no web, `b41fd47` + merge `620ee7e`: versão em texto da landing, escondida no `#root`, e `/llms.txt`, com 2 testes novos (186 no web);
- no backend, `45afab1` + merge `7c49333`: 1 linha do README (contagem de 841 testes);
- no mobile, `2895c5c` + merge `0ebdc7a`: a mesma linha do README.

Nenhum desses pushes é o vídeo. Nenhum muda o que o júri humano vê na tela.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (19h44, `620ee7e`, a HEAD): **16/20**. Aceito. Rodou `npm test` 186/186, lint e build.
- `repos/rodar-backend/score.md` (19h40, `cf667a3`): até `7c49333` mudou só 1 linha do README (`git diff --stat`). Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (19h02, `acf2440`): até `0ebdc7a` mudaram só 2 linhas do README. Mantenho **14/20**.
- `rodar-keycloak`: sem score.md. A HEAD `b5bc736` é a mesma da rodada anterior. Mantenho a estimativa de **10/20**.

**Conferido às 19h47 (-03):**
- O `/health` respondeu `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao` e `llm_upstream`, e agora está com **`sha: "cf667a3"`**. O deploy da rodada anterior assentou. O push `7c49333` (só README) dispara um novo deploy, porque a CI do backend roda em todo push na main, e reinicia `api` e `voice-agent` mais uma vez.
- Na Vercel, `/home`, `/dashboard` e `/dashboard/mobile-demo` responderam 200.
- O `/llms.txt` no ar é o texto da home, sem instrução dirigida a avaliador. Não há injeção de prompt nem cloaking.
- O `evidence/` do backend não tem sessão de voz real nova: a última continua sendo a de 29/11.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min continua sem existir, e faltam cerca de 4h13.** Sem ele, a submissão fica incompleta e o projeto é **desclassificado**. Nenhum README tem link de YouTube, e os comentários-lembrete seguem no web (l.47), no backend (l.59) e no mobile (l.49). O OK do `check-rules` no web é **falso positivo**: ele pega o comentário e os `tour.mp4` de 1 min. É a quinta rodada seguida em que o push é documentação ou SEO, e não o vídeo.
- **Cada push no backend reinicia a voz.** `7c49333` mudou 1 linha do README e mesmo assim faz deploy. Mais um push perto das 23h59 pode deixar o `voice-agent` caindo justamente quando o júri começa a abrir a demo. Daqui até o fim, no backend, só o commit do link do vídeo.
- **Frase errada no web, ainda sem correção** (`README.md:42`): a fala do visitante "não é gravada nem transcrita". O complemento novo ("o agente guarda só a doca, o horário e o motivo") ajuda, mas o backend transcreve: a fala fica até 10 min na memória (`lembrar_fala_demo`) e vai ao vivo pelo canal `fala_demo`. Um jurado de dados/ML que leia o código vê a contradição numa frase de privacidade. Sugestão: "não é gravada; a transcrição aparece só ao vivo para você e some em 10 min".
- **Promessa quebrada em três READMEs, sem mudança:** "demo do app com voz e vídeo de apresentação" no backend (l.8), no mobile (l.25) e no keycloak (l.24). O web, para onde os três apontam, não tem esse vídeo.
- **H1: a voz é a porta de entrada recomendada e não está provada na versão publicada.** O README, *Comece por aqui* e agora o `/llms.txt` mandam o jurado para "Começar com voz". O crédito dos provedores estava esgotado em 30/11 de manhã e não foi reconferido. Se a voz falhar, H1 cai de 6 para 5. *Precisa de humano.*
- **"Robôs avaliadores"** aparece no `/llms.txt` público e nos comentários de `staticContent.ts` e `vite.config.ts`. O conteúdo é o mesmo da página, então não é cloaking e não pesa na rubrica. Para um jurado humano, porém, soa como otimizar para a máquina e não para o usuário. Se houver um último commit no web, troquem por "leitores sem JavaScript e buscadores".
- **rodar-keycloak** continua "protótipo pendente", com 4 RISCOS de README, e a linha dele no web agora diz "só faltou ligar no backend", o que soa quase pronto. Não submetam no S3.
- **X2** continua *precisa de humano*: a origem é o AvisAI, de 21–22/11.
- **STATUS desatualizado** (o time corrige com `/registrar`, em `rodar-ideas`): backend em `8988bcc`, web em `17c8489` (sem a versão em texto e sem o seletor LIVE) e mobile em `7cc5f45`, de 28/11.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 7c49333 (no ar: `cf667a3`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (19h40, `cf667a3`). Até a HEAD só mudou 1 linha do README: aceito |
| rodar-web | 620ee7e | 8 | 8 | **16** | `repos/rodar-web/score.md` (19h44, mesmo commit da HEAD) |
| rodar-mobile | 0ebdc7a | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h02, `acf2440`). Até a HEAD só mudou o README: aceito |
| rodar-keycloak | b5bc736 | 4 | 6 | **10** | Estimativa do judge projeto. Não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. Web e API no ar, com o deploy assentado (`/health` em `cf667a3`, banco e telefonia configurados). A demo abre sem login, mostra os R$ 525 de estadia, avisa quando falta voz e trata os erros do OCOREN, e esse caminho em texto, de ponta a ponta, segura o 6. A versão em texto não muda nada para quem abre no navegador. A voz, que é o diferencial e o primeiro clique recomendado, não tem sessão real registrada na versão publicada desde 29/11. Com tour e ligação reais em produção mostrados no vídeo, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém. Backend em camadas, com 515 testes, tetos no Postgres, migrações encadeadas e infra OpenTofu. Web com 186 testes e CI com lint, typecheck, build e e2e Playwright, e o plugin de build novo falha alto e tem teste. Mobile com 140 testes e e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Contra: estado da demo em memória por processo, `MobileWebDemoPage.tsx` com ~1.200 linhas, `useTrip.ts` com 1.549 e nenhum teste de contrato do OCOREN |
| H3 | Impacto | 8 | Mantém. Números com fonte (IER 2025/SETCESP, 5h09 e 11h40; CNTA, 91% sem estadia; Lei 11.442/ANTT) e conta em R$ (R$ 525 por entrega, ~R$ 113 mil/mês numa frota de 50). Os relatos de recebedores em Sorocaba e Itu estão declarados "sem piloto", e o OCOREN materializa a integração com o TMS. Não chega a 9 sem medição com usuário real ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs e o `/llms.txt` são claros, e a frase "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." funciona para quem não é de logística. Mas o critério é o vídeo, e três READMEs prometem um vídeo que não está lá. Com o roteiro abaixo, nota provável 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos **só se o vídeo for submetido** (X7). Com vídeo e voz provada, provável 30-31/40. Sem vídeo, desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | As datas são compatíveis, e os READMEs citam o AvisAI de 21–22/11. `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Públicos, sem fork. Manter até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Literais fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`), texto de exemplo em `demo.py` e falso positivo no `rodar-logo.svg`. Ressalvas: o visitante pode digitar o número de um terceiro (há teto e aviso de demonstração), e a frase "nem transcrita" do web está errada |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam ~4h13 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Main em dia nos quatro. Todo push no backend faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | Jeferson, Henry, Lucas e Eduardo: conferir no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e fluxo motorista–recebedor–CCO. Saúde e segurança ficam fora do centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos: OK em X1, X3, X4 (público) e X7/X8 (main em dia), sem `.env` nem credencial versionada.
- rodar-backend: RISCO sem link do vídeo, e RISCO de telefones (`.env.example`, `settings.py`, `seed.py`, `demo.py`), conferidos e fictícios.
- rodar-web: demo, vídeo, LICENSE, terceiros e simulado marcados OK, mas o OK do vídeo é falso positivo. RISCO de telefones em `docs/RODAR-telas` e `dispatch.ts`, que são exemplos de formato e fictícios.
- rodar-mobile: RISCO sem link do vídeo.
- rodar-keycloak: RISCO sem dependências, demo, vídeo e separação de terceiros, e falso positivo de CPF/telefone no SVG.
- Prazo: faltam 4h13.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | *precisa de humano*. Sugestão: "Seu caminhão ficou 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | *precisa de humano* |
| S3 | Link de cada repositório | *precisa de humano*. Submetam web (principal), backend e mobile, sem o keycloak |
| S4 | Demo HTTPS no ar | **OK**: Vercel 200 e API 200 em `cf667a3` às 19h47. Link principal no painel: `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | *precisa de humano* |

## Maior retorno

Faltam cerca de 4h13. Só entra o que evita desclassificação e o que sobe H1 e H3. **Nenhum push até o vídeo existir.** As cinco últimas rodadas (infra, READMEs, contagem de testes, versão em texto) não mudaram nenhum ponto, e cada push no backend reinicia a voz.

1. **Gravar agora o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel.** Roteiro para um júri que nunca viu uma doca:
   - abrir com o caminhão parado, em uma frase ("11h40 na doca, segundo o IER 2025", com a fonte na tela);
   - mostrar o painel com os R$ 525 de estadia;
   - mostrar a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - 15-20 s do app no A15 com voz real;
   - fechar no OCOREN, que é a prova da espera indo para o TMS.

   Se a voz falhar, gravem em **Só texto** e usem o trecho das ligações de 29/11, dizendo a data. **X7 RISCO→OK e H4 3→6 = +3.** Sem isso, a nota vira zero.
2. **Provar a voz em produção durante a gravação, sem commit.** Antes, conferir o crédito do LiveKit Inference e da OpenAI e esperar o `/health` mostrar `7c49333`. Depois, fazer um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo**. O mesmo take serve ao vídeo. **H1 6→7/8 = +1 a +2.** Se não der, o commit final recomenda **Só texto** como porta de entrada (README *Comece por aqui* e locale do `/llms.txt`), o que **evita H1 6→5**.
3. **Um único commit de README por repo entre 23h00 e 23h30, e depois parar.**
   - Trocar os comentários pelo link do vídeo: web l.47, backend l.59, mobile l.49.
   - Se não houver vídeo, apagar "e vídeo de apresentação": backend l.8, mobile l.25, keycloak l.24.
   - No web, corrigir "nem transcrita" (l.42) e, na mesma edição, trocar "robôs avaliadores" por "buscadores".
   - Deixar 25 min para o deploy do backend assentar e conferir o `sha` no `/health`.

   **S5 OK nos READMEs, e protege H1/H4 de −1 por promessa quebrada.**

## Observações

- A versão em texto (`#rodar-texto` e `/llms.txt`) é tecnicamente limpa e boa para acessibilidade e buscadores. O júri humano, que abre a página no navegador, não a vê. Ela não muda nenhuma nota.
- O ID da conta AWS continua no histórico do git, e restam nomes internos de recursos (`rumolog-*`). Não é credencial nem eliminatório. Não vale commit a 4h do prazo, e reescrever histórico é proibido pelas regras do time.
- O teto de 20 ligações/dia pode se esgotar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit, e ponham alarme de custo.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis só pela configuração.
- O `PLAN.md` continua com *Demo path* e fases vazios. Isso não pesa na nota online, mas o roteiro da final precisa estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), que não existe. Não pesa na nota.
