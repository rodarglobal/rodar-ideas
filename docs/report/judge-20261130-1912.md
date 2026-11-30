# Judge: RODAR (projeto), 2026-11-30 19:12

Gatilho: push na main de rodar-backend 03f5f28 por HenryFacens. Repositórios avaliados: rodar-backend 03f5f28, rodar-web fddc7aa, rodar-mobile 2469934, rodar-keycloak b5bc736.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 4h47 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1903](judge-20261130-1903.md), 25/40): **a nota não muda.** Entre 18h59 e 19h07 entraram mais três temas, todos só de README:
- `docs/readme-revisao-bot` nos quatro repos ("revisão a partir da leitura de um avaliador automático"): web +10/−10, mobile 1 linha, keycloak 1 linha, backend parte dos +21/−13;
- `docs/readme-sem-conta-aws` no backend (`cb61438`): sai do README o ID da conta AWS, o nome da empresa e o usuário IAM;
- `docs/readme-links-cruzados` no web (`e59ee46`), que já tinha entrado nos outros três.

Ponto de partida, conferido:
- `repos/rodar-backend/score.md` (19h10, sobre `03f5f28`, a HEAD): **16/20**. Aceito.
- `repos/rodar-web/score.md` (18h53, `17c8489`): até `fddc7aa`, `git diff --stat` mostra só `README.md` (+10/−10). Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (19h02, `acf2440`): até `2469934`, só a frase "Em uma frase" do README. Mantenho **14/20**.
- `rodar-keycloak`: sem score.md. De `86e3304` a `b5bc736`, só uma frase do README, que agora diz "protótipo pendente" no topo. Mantenho a estimativa de **10/20**.

**Conferido às 19h12 (-03):** o `/health` respondeu `ok`, `banco_ok`, `sip_configurado`, `demo_ligacao`, `llm_upstream` e `twilio_configurado`, todos `true`, com `sha: "03f5f28"`. O deploy da HEAD assentou. A Vercel deu 200 em `/home` e `/dashboard/mobile-demo`. Isso é só o código HTTP: não abri as telas, não abri tour nem fiz ligação. O `evidence/` do backend não mudou. A última sessão real de voz registrada continua sendo a de 29/11.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 4h47.** Sem ele, a submissão fica incompleta e o projeto é **desclassificado**. Nenhum README tem o link. Os lembretes em comentário continuam no web (l.46), no backend (l.59) e no mobile (l.49). O OK do `check-rules` no web é **falso positivo**, porque pega o comentário e os `tour.mp4` de 1 min. Desde 18h54 entraram cinco rodadas de README nos quatro repos, a última feita para agradar um avaliador automático. O vídeo continua sem sinal.
- **A promessa quebrada continua em três READMEs.** O aviso "Comece por lá: … demo do app com voz e vídeo de apresentação" está no backend (l.8), no mobile (l.25) e no keycloak (l.24). O web, para onde os três apontam, não tem esse vídeo.
- **Frase nova do web que não bate com o backend.** A linha da demo com voz (`README.md`, *Links no ar*) agora diz que a fala do visitante na ligação "não é gravada **nem transcrita**". O backend transcreve, sim: a fala passa pelo modelo, fica até 10 min na memória (`ligacoes.lembrar_fala_demo`, `VIDA_FALA_DEMO_S`) e vai ao vivo para quem pediu, pelo canal `fala_demo` (`conversa.py:124-125`). O que é verdade é que não vai para o banco nem para evento gravado. Um jurado de dados/ML que leia o código vê a contradição numa frase de privacidade. Não é eliminatório, mas é a única afirmação do README que o código desmente. Corrijam no commit final ("não é gravada: a transcrição só aparece ao vivo para você e some em 10 min").
- **H1: a voz é a porta de entrada e não está provada na versão publicada.** Os dois provedores estavam sem crédito em 30/11 de manhã, e o crédito novo não foi reconferido. Se faltar crédito, o primeiro clique recomendado mostra "voz indisponível", e **H1 cai de 6 para 5**. *Precisa de humano.*
- **O keycloak segue na tabela dos quatro READMEs** como "protótipo pendente". O README dele continua sem dependências, demo, vídeo e separação de terceiros (4 RISCOS no `check-rules`). Não submetam no S3.
- **X2, sem mudança:** os READMEs dizem que o projeto começou como AvisAI em 21–22/11, depois da abertura. *Precisa de humano.*
- **X6, a ressalva continua:** `/auth/sso` é sem senha, e um visitante pode digitar o número de outra pessoa na ligação da demo. Há teto, e a ligação se anuncia como demonstração.
- **Deploy perto do prazo:** cada push no backend reinicia `api` e `voice-agent`. Um push às 23h50 pode deixar a demo fora do ar na hora da avaliação.
- **STATUS desatualizado** (quem corrige é o time, com `/registrar`, em `rodar-ideas`, o que não esbarra no X8): backend em `8988bcc`, web em `17c8489` e mobile em `7cc5f45` (28/11, ainda cita o GitHub Pages, que dá 404).

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 03f5f28 (no ar, mesmo `sha`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (19h10, mesmo commit da HEAD) |
| rodar-web | fddc7aa | 8 | 8 | **16** | `repos/rodar-web/score.md` (18h53, `17c8489`). Até a HEAD só mudou o README: aceito |
| rodar-mobile | 2469934 | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h02, `acf2440`). Até a HEAD só mudou 1 linha do README: aceito |
| rodar-keycloak | b5bc736 | 4 | 6 | **10** | Estimativa do judge projeto. Só mudou 1 frase do README. O código não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar, com banco e telefonia configurados no `/health` às 19h12. A demo abre sem login, mostra os R$ 525 de estadia, avisa quando a voz falta e trata os erros do OCOREN. O caminho em texto, de ponta a ponta, segura o 6. A voz, que é o diferencial e o primeiro clique recomendado, não tem sessão real registrada na versão publicada desde 29/11. O e2e de 20/20 no Galaxy A15 foi contra um backend local. Com um tour e uma ligação reais em produção, mostrados no vídeo, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém, porque o código não mudou. O backend tem camadas separadas, 515 testes, tetos no Postgres e migração encadeada, com infra em OpenTofu. O web tem 184 testes e CI com lint, typecheck, build e e2e com Playwright. O mobile tem 140 testes e um e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Pesam contra: o estado da demo em memória por processo, `MobileWebDemoPage.tsx` (cerca de 1.200 linhas), `useTrip.ts` (1.549) e a falta de teste de contrato do OCOREN. O keycloak não soma, porque não está ligado |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ (R$ 525 por entrega, cerca de R$ 113 mil por mês numa frota de 50) e relatos de recebedores em Sorocaba e Itu, agora com "ainda sem piloto" escrito no web. O OCOREN materializa a integração com o TMS. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs estão claros, e a frase do topo ("para que o caminhão não fique parado de graça") é boa para quem não é de logística. Mas o critério é o vídeo, e três READMEs prometem um vídeo que não está lá. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e em 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Pelas datas, o código é de depois da abertura. Os READMEs citam o AvisAI de 21–22/11. `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork. Precisam continuar assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` e `carlos@rotasul.test` (`seed.py`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`) e um falso positivo no `rodar-logo.svg`. Ressalvas: `/auth/sso` sem senha, com teto, e a frase "nem transcrita" do web, que está errada (ver *Alertas*) |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam cerca de 4h47 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | A main está em dia com o remote nos quatro. Todo push no backend faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4: Jeferson, Henry, Lucas e Eduardo. Conferir se bate com o painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo entre motorista, recebedor e CCO. Nada de saúde ou segurança no centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos estão OK: X1, X3, X4, X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- rodar-backend: RISCO sem link do vídeo; RISCO telefones (`.env.example`, `settings.py`, `seed.py`), conferidos e fictícios.
- rodar-web: tudo OK, mas o OK do vídeo é falso positivo; RISCO telefones em `docs/RODAR-telas` e `dispatch.ts` (`+5511999999999`, exemplo de formato).
- rodar-mobile: RISCO sem link do vídeo.
- rodar-keycloak: RISCO sem dependências, sem demo, sem vídeo e sem separação de terceiros; falso positivo de telefone no SVG.
- Prazo: faltam 4h47.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. A frase do topo dos READMEs serve. Versão curta: "O caminhão para 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam web (principal), backend e mobile. O keycloak não deve ser submetido |
| S4 | Demo HTTPS no ar | **OK.** A Vercel e o backend respondem 200 às 19h12. No painel, usem `rodar-web-beta.vercel.app/home` como link principal |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 4h47. Só entra o que evita a desclassificação e o que sobe H1 e H3. **Parem os pushes de README até o vídeo existir.** Melhorar o README para um avaliador automático não muda ponto nenhum: o júri pontua H4 pelo vídeo.

1. **Gravar já o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel.** Gravem sobre a produção atual (`sha 03f5f28`):
   - abram com o caminhão parado ("11h40 em média num CD de SP"), com a fonte na tela, em uma frase, para um júri que não é de logística;
   - mostrem o painel com os R$ 525;
   - mostrem a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - mostrem 15-20 s do app nativo no A15 com voz real;
   - fechem no OCOREN, a prova da espera que vai para o TMS.

   Se a voz falhar, gravem em **Só texto** e usem o trecho das ligações de 29/11, dizendo que é de 29/11. Ganho: **X7 RISCO→OK e H4 3→6 = +3**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em produção durante a gravação, sem commit.** Confirmem antes o crédito da OpenAI e do LiveKit. Depois façam um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo**. O mesmo take serve para o vídeo. Ganho: **H1 6→7/8 = +1 a +2**. Se não der, o commit final troca a recomendação para **Só texto**, o que **evita H1 6→5**.
3. **Um único commit de README por repositório, entre 23h00 e 23h30. Depois, parar.** Ele deve:
   - trocar os comentários (web l.46, backend l.59 e mobile l.49) pelo link do vídeo;
   - se o vídeo não sair, apagar "e vídeo de apresentação" do aviso nos três READMEs (backend l.8, mobile l.25 e keycloak l.24);
   - no web, corrigir "não é gravada nem transcrita" para o que o código faz;
   - no keycloak, só se sobrar tempo, acrescentar as três linhas que o `check-rules` pede (dependências, terceiros e "demo/vídeo: ver rodar-web").

   Ganho: **S5 OK nos READMEs** e nenhuma promessa quebrada no caminho que o jurado segue. Isso **protege H1/H4 de −1 por percepção**. Deixem 25 min de folga para o deploy do backend assentar antes das 23h59 e confiram o `sha` no `/health`.

## Observações

- Desde 10h00, cerca de vinte pushes foram só de README, e cada um disparou deploy e duas ou mais rodadas de judge. O commit mais recente do web e do mobile tem a mensagem "revisão a partir da leitura de um avaliador automático". O único item que desclassifica, o vídeo, continua sem link a menos de 5h do prazo.
- Tirar o ID da conta AWS do README (`cb61438`) foi boa higiene, mas não muda nota: o ID não é segredo, e ele continua em `infra/`.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis da Vercel e da AWS só se mexem pela configuração. Ponham alarme de custo e acompanhem o teto de ligações por dia durante a avaliação.
- O `PLAN.md` continua com o *Demo path* e as fases vazios. Não pesa na nota, mas o roteiro da final precisa estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), e ela não existe. Não pesa na nota, e depois de 23h59 já não dá para criar.
