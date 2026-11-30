# Judge: RODAR (projeto), 2026-11-30 19:03

Gatilho: push na main de rodar-mobile acf2440 por HenryFacens. Repositórios avaliados: rodar-backend 38a12ea, rodar-web 4b54c66, rodar-mobile acf2440, rodar-keycloak 86e3304.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 4h56 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1854](judge-20261130-1854.md), 25/40): **a nota não muda.** Entre 18h57 e 19h00 entraram dois temas, os dois só de README (`docs/readme-hub` no keycloak e `docs/readme-links-cruzados` nos quatro):
- **backend `08d97b2` → `38a12ea`** (README, +10/−3), **web `17c8489` → `4b54c66`** (README, +5/−5), **mobile `e612796` → `acf2440`** (README, +10/−3) e **keycloak `0a49e3a` → `86e3304`** (README, +17/−5). A mesma tabela de repositórios aparece agora nos quatro, com o rodar-web como principal. O keycloak se declara "protótipo pendente, não testado em produção" e diz que o backend não valida o token dele.
- `repos/rodar-mobile/score.md` foi refeito às 19h02 sobre `acf2440`, que é a HEAD, e dá **14/20**. Aceito.
- `repos/rodar-web/score.md` (18h53, `17c8489`) e `repos/rodar-backend/score.md` (16h51, `6c01e0f`) são anteriores à HEAD. Conferi `git diff --stat`: depois deles só mudou o `README.md`. Mantenho **16/20** nos dois.

**Conferido às 19h04 (-03):** a Vercel deu 200 em `/home` e `/dashboard/mobile-demo`. O `/health` deu 200 com `ok`, `banco_ok`, `sip_configurado`, `demo_ligacao` e `llm_upstream`, todos `true`, e `sha: "08d97b2"`. A HEAD `38a12ea` só muda o README, então o deploy dela vai reiniciar as tasks à toa. O `evidence/` do backend não mudou: a última sessão real de voz registrada continua sendo `demo-ao-vivo-2026-11-29.md`. Não abri tour nem fiz ligação.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 4h56.** Sem ele, a submissão fica incompleta e o projeto é **desclassificado**. Nenhum README tem o link. Só há lembretes em comentário: web l.46, backend l.59 e mobile l.49. O OK do `check-rules` no web é **falso positivo**, porque pega o comentário e os `tour.mp4` de 1 min. Desde 18h54 entraram mais dois pushes de README em quatro repos, e o vídeo continua sem sinal.
- **A promessa quebrada cresceu, e agora está em três READMEs.** O aviso "Comece por lá: … demo do app com voz e vídeo de apresentação" está no backend (l.8), no mobile (l.25) e, desde `86e3304`, também no keycloak (l.24). O web, que é para onde os três apontam, não tem esse vídeo. Um jurado que siga a seta e não ache o vídeo perde confiança no resto.
- **O keycloak ficou mais visível.** Agora os quatro READMEs têm a mesma tabela, com o keycloak na última linha. O README dele melhorou e é honesto ("só faltou ligar no backend"), mas o `check-rules` continua com 4 RISCOS: faltam a seção de dependências, o link de demo, o link de vídeo e a separação de terceiros. Para um jurado de produto, "só faltou ligar" quer dizer "não está pronto". Não submetam no S3.
- **H1: a voz é a porta de entrada e não está provada na versão publicada.** `repos/rodar-backend/STATUS.md` registra os dois provedores sem crédito em 30/11, e o crédito novo não foi reconferido. Se faltar crédito, o primeiro clique recomendado mostra "voz indisponível", e **H1 cai de 6 para 5**. *Precisa de humano.*
- **O modo LIVE do painel não foi testado na URL pública.** *Precisa de humano.*
- **X2, sem mudança:** os READMEs dizem que o projeto começou como AvisAI em 21–22/11, depois da abertura. *Precisa de humano.*
- **X6, a ressalva continua:** `/auth/sso` é sem senha, e um visitante pode digitar o número de outra pessoa na ligação da demo. Há teto, e a ligação se anuncia como demonstração.
- **Deploy perto do prazo:** cada push de README reinicia a API (o `/health` ainda está um commit atrás). Um push às 23h50 pode deixar a demo fora do ar exatamente na hora da avaliação.
- **STATUS desatualizado** (quem corrige é o time, com `/registrar`, em `rodar-ideas`, o que não esbarra no X8):
  - backend em `8988bcc`;
  - web em `17c8489`, sem os links cruzados;
  - mobile em `7cc5f45`, de 28/11. Ainda lista o GitHub Pages, que dá 404, e "136 testes", quando são 140.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 38a12ea (no ar `08d97b2`, mesmo código) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (16h51, `6c01e0f`). Até a HEAD só mudou o README: aceito |
| rodar-web | 4b54c66 | 8 | 8 | **16** | `repos/rodar-web/score.md` (18h53, `17c8489`). Até a HEAD só mudou o README: aceito |
| rodar-mobile | acf2440 | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h02, mesmo commit da HEAD) |
| rodar-keycloak | 86e3304 | 4 | 6 | **10** | Estimativa do judge projeto. O README ficou honesto sobre o estado, mas o código não mudou e ele continua desligado da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar, com banco e telefonia configurados no `/health`. A demo abre sem login, mostra os R$ 525 de estadia, avisa quando a voz falta e trata os erros do OCOREN. O caminho em texto, de ponta a ponta, segura o 6. A voz, que é o diferencial e o primeiro clique recomendado, não tem sessão real registrada na versão publicada desde 29/11. O e2e de 20/20 no Galaxy A15 foi contra um backend local. Com um tour e uma ligação reais em produção, mostrados no vídeo, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém, porque o código não mudou. O backend tem camadas separadas, 515 testes, tetos no Postgres e migração encadeada. O web tem 184 testes e CI com lint, typecheck, build e e2e com Playwright. O mobile tem 140 testes, conferidos às 19h02, e um e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Pesam contra o estado da demo em memória por processo, `MobileWebDemoPage.tsx` (cerca de 1.200 linhas), `useTrip.ts` (1.549) e a falta de teste de contrato do OCOREN. O keycloak não soma, porque não está ligado |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ e relatos de recebedores em Sorocaba e Itu. O OCOREN materializa a integração com o TMS. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs estão claros e agora se apontam uns para os outros, mas o critério é o vídeo, e três deles prometem um vídeo que não está lá. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e em 25/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Pelas datas, o código é de depois da abertura. Os READMEs citam o AvisAI de 21–22/11. `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork. Precisam continuar assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`), o exemplo em `demo.py:144`, `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`) e um falso positivo no `rodar-logo.svg`. A ressalva é o `/auth/sso` sem senha, com teto |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam cerca de 4h56 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | A main está em dia com o remote nos quatro. Todo push faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4: Henry, Lucas, Jeferson e Eduardo. Conferir se bate com o painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo entre motorista, recebedor e CCO |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos estão OK: X1, X3, X4, X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- O backend e o mobile não têm o link do vídeo no README. O OK do web é falso positivo.
- Os possíveis telefones do backend e do web são todos fictícios (padrão `9000000x` e `999999999`).
- O README do keycloak não tem dependências, demo, vídeo nem a separação de terceiros, e há um falso positivo no SVG.
- Prazo: faltam 4h56.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. A frase nova do topo dos READMEs serve ("plataforma com um agente de voz com IA que conecta motorista, recebedor e a central…, para que o caminhão não fique parado de graça"). Versão curta: "O caminhão para 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam web (principal), backend e mobile. O keycloak não deve ser submetido |
| S4 | Demo HTTPS no ar | **OK.** A Vercel e o backend respondem 200. No painel, usem `rodar-web-beta.vercel.app/home` como link principal |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 4h56. Só entra o que evita a desclassificação e o que sobe H1 e H3. **Parem os pushes de README até o vídeo existir.**

1. **Gravar já o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel.** Gravem sobre a produção atual:
   - abram com o caminhão parado ("11h40 em média num CD de SP"), com a fonte na tela, em uma frase, para um júri que não é de logística;
   - mostrem o painel com os R$ 525;
   - mostrem a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - mostrem 15-20 s do app nativo no A15 com voz real;
   - fechem no OCOREN, a prova da espera que vai para o TMS.

   Se a voz falhar, gravem em **Só texto** e usem o trecho das ligações de 29/11, dizendo que é de 29/11. Ganho: **X7 RISCO→OK e H4 3→6 = +3**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em produção durante a gravação, sem commit.** Confirmem antes o crédito da OpenAI e do LiveKit. Depois façam um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo**. O mesmo take serve para o vídeo. Ganho: **H1 6→7/8 = +1 a +2**. Se não der, o commit final troca a recomendação para **Só texto**, o que **evita H1 6→5**.
3. **Um único commit de README nos repositórios, entre 23h00 e 23h30. Depois, parar.** Ele deve:
   - trocar os comentários (web l.46, backend l.59 e mobile l.49) pelo link do vídeo;
   - se o vídeo não sair, apagar "e vídeo de apresentação" do aviso nos três READMEs (backend l.8, mobile l.25 e keycloak l.24);
   - no keycloak, só se sobrar tempo, acrescentar as três linhas que o `check-rules` pede (dependências, terceiros e "demo/vídeo: ver rodar-web").

   Ganho: **S5 OK nos READMEs** e nenhuma promessa quebrada no caminho que o jurado segue. Isso **protege H1/H4 de −1 por percepção**. Deixem 25 min de folga para o deploy assentar antes das 23h59.

## Observações

- Desde 10h00, cerca de quinze pushes foram só de README, e cada um disparou deploy e duas ou mais rodadas de judge. O único item que desclassifica, o vídeo, continua sem link a menos de 5h do prazo.
- O `/health` mostra `08d97b2`, um commit atrás da HEAD. O deploy de `38a12ea`, que é só README, vai trocar as tasks de novo.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis da Vercel e da AWS só se mexem pela configuração. Ponham alarme de custo e acompanhem o teto de 20 ligações por dia durante a avaliação.
- O `PLAN.md` continua com o *Demo path* e as fases vazios. Isso não pesa na nota, mas o roteiro da final precisa estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), e ela não existe. Não pesa na nota, e depois de 23h59 já não dá para criar.
