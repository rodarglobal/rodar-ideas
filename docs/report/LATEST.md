# Judge: RODAR (projeto), 2026-11-30 18:54

Gatilho: push na main de rodar-web 17c8489 por HenryFacens. Repositórios avaliados: rodar-backend 08d97b2, rodar-web 17c8489, rodar-mobile e612796, rodar-keycloak 0a49e3a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 5h05 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1652](judge-20261130-1652.md), 25/40): **a nota não muda.** Às 18h52 entrou um único tema, nos três repos de código, e só no README (`docs/readme-keycloak-testes`):
- **web `75fd987` → `17c8489`**, **backend `6c01e0f` → `08d97b2`** (+4/−3) e **mobile `e34b390` → `e612796`** (+5/−5). O `rodar-keycloak` passa a aparecer como quarto repositório, "auxiliar, protótipo pendente". A contagem de testes vai de 837 para 839 (515 no backend, 184 no web e 140 no mobile).
- **keycloak:** sem commit novo.
- `repos/rodar-web/score.md` foi refeito às 18h53 sobre `17c8489` e mantém **16/20**. Aceito, porque é do commit da HEAD.
- `repos/rodar-backend/score.md` é de 16h51, sobre `6c01e0f`. Ele tem menos de 1 dia, mas é anterior à HEAD. Conferi: `git diff 6c01e0f 08d97b2` mexe só no `README.md`. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` é de 28/11 (`cd9f62e`): tem mais de 1 dia. Conferi `e34b390..e612796` e só o README mudou. Mantenho a estimativa de **14/20** da rodada anterior.

**Conferido às 18h54 (-03):**
- A Vercel deu 200 em `/home`, `/dashboard` e `/dashboard/mobile-demo`. Como é SPA, isso prova que o site está no ar, não que as telas renderizam.
- O `/health` deu `ok`, `banco_ok`, `sip_configurado`, `demo_ligacao` e `llm_upstream`, todos `true`, com `sha: "6c01e0f"`. É o mesmo código da HEAD `08d97b2`.
- **Os três READMEs continuam sem o link do vídeo.** Só há comentários de lembrete: web l.46, backend l.52 e mobile l.42.
- O `evidence/` do backend não mudou. A última sessão real de voz registrada ainda é `demo-ao-vivo-2026-11-29.md`.
- Não abri tour nem fiz ligação, para não gastar crédito nem discar para ninguém.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 5h05.** Sem ele, a submissão fica incompleta e o projeto é **desclassificado**. O OK do `check-rules` no rodar-web é **falso positivo**, porque pega o comentário da l.46 e os `tour.mp4` de 1 min. Nas últimas 2 horas, o único push foi de README, e ainda não há sinal do vídeo.
- **Promessa quebrada nos READMEs:** os avisos do backend (l.8) e do mobile (l.25) dizem que o rodar-web tem o "vídeo de apresentação", e ele não tem.
- **O Keycloak agora aparece nos três READMEs.** Isso aumenta a chance de o jurado abrir um repo que o `check-rules` marca com 4 RISCOS: o README dele não tem dependências, demo, vídeo nem a separação do que é de terceiros. A declaração "não testado em produção, não ligado à demo" é honesta e cumpre a regra de declarar, mas um jurado de produto lê isso como algo incompleto. Ou ele recebe um README mínimo antes das 23h59, ou sai da primeira tabela do web e fica só no rodapé.
- **H1: a voz é a porta de entrada, e não está provada na versão publicada.** `repos/rodar-backend/STATUS.md` registra os dois provedores sem crédito em 30/11, e o crédito novo não foi reconferido. Se faltar crédito, o primeiro clique recomendado mostra "voz indisponível": **H1 6→5**. *Precisa de humano.*
- **O modo LIVE do painel não foi testado na URL pública.** *Precisa de humano.*
- **X2, sem mudança:** os READMEs dizem que o projeto começou como AvisAI em 21–22/11, depois da abertura, e o rastro "tira-unmute" continua no histórico. *Precisa de humano.*
- **X6, a ressalva continua:** `/auth/sso` é sem senha, e um visitante pode digitar o número de outra pessoa na ligação da demo. Há teto, e a ligação se anuncia como demonstração.
- **STATUS desatualizado:**
  - o web está em `75fd987` e não registra o Keycloak nem os 839 testes;
  - o backend está em `8988bcc`;
  - o mobile está em `7cc5f45`, de 28/11, e ainda lista o GitHub Pages como entregue.
  - Quem corrige é o time, com `/registrar`. É commit em `rodar-ideas`, então não esbarra no X8.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 08d97b2 (no ar `6c01e0f`, mesmo código) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (16h51, `6c01e0f`). Até a HEAD só mudou o README: aceito |
| rodar-web | 17c8489 | 8 | 8 | **16** | `repos/rodar-web/score.md` (18h53, mesmo commit da HEAD) |
| rodar-mobile | e612796 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20, `cd9f62e`) é de 28/11. Depois dele só mudou o README: o link da demo foi para a Vercel (200), e o Keycloak está declarado |
| rodar-keycloak | 0a49e3a | 4 | 6 | **10** | Estimativa do judge projeto, sem commit novo. Faltam dependências, demo, vídeo e a separação de terceiros no README |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar, com banco e telefonia configurados no `/health`. A demo abre sem login, mostra os R$ 525 de estadia, avisa quando a voz falta e trata os erros do OCOREN. O caminho em texto, de ponta a ponta, segura o 6. A voz, que é o diferencial e o primeiro clique recomendado, não tem sessão real registrada na versão publicada, e o crédito não foi reconferido. Com um tour e uma ligação registrados hoje, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém, porque o código não mudou. Backend com camadas separadas, 515 testes, tetos no Postgres e migração encadeada. Web com 184 testes e CI com lint, typecheck, build e e2e com Playwright. Mobile com 140 testes e um e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Pesam contra o estado da demo em memória por processo, `MobileWebDemoPage.tsx` (cerca de 1.200 linhas), `useTrip.ts` (cerca de 1.550) e a falta de teste de contrato do OCOREN. O Keycloak não soma, porque não está ligado à demo |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ e relatos de recebedores em Sorocaba e Itu. O OCOREN materializa a integração com o TMS. A ideia de tenants por transportadora é promessa, não muda impacto. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs são claros e têm uma frase de apresentação boa, mas o critério é o vídeo. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 25-26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Pelas datas, o código é de depois da abertura. Os READMEs citam o AvisAI de 21–22/11, e o rastro "tira-unmute" ficou no histórico. `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` e `carlos@rotasul.test` (`seed.py`), o exemplo em `demo.py`, `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`) e um falso positivo no SVG do keycloak. A ressalva é o `/auth/sso` sem senha, com teto |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam cerca de 5h05 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | A main está em dia com o remote nos quatro. Todo push faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4: Henry, Lucas, Jeferson e Eduardo. Conferir se bate com o painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo entre motorista, recebedor e CCO |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos estão OK: X1, X3, X4, X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- O backend e o mobile não têm o link do vídeo no README. O OK do web é falso positivo.
- Os possíveis telefones do backend e do web são todos fictícios ou placeholders.
- O README do keycloak não tem dependências, demo, vídeo nem a separação de terceiros, e há um falso positivo num SVG.
- Prazo: faltam 5h05.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. A frase do topo dos READMEs serve. Uma versão curta: "O caminhão para 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam web (principal), backend e mobile. O keycloak, do jeito que está, não deve ser submetido |
| S4 | Demo HTTPS no ar | **OK.** A Vercel e o backend respondem 200. No painel, usem `rodar-web-beta.vercel.app/home` como link principal |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 5h05. Só entra o que evita a desclassificação e o que sobe H1 e H3.

1. **Gravar já o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel. Nada de commit até ele existir.** Gravem sobre a produção atual:
   - abram com o caminhão parado ("11h40 em média num CD de SP"), com a fonte na tela;
   - mostrem o painel com os R$ 525;
   - mostrem a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - fechem no OCOREN, a prova da espera que vai para o TMS.

   Se a voz falhar, gravem em **Só texto** e usem o trecho das ligações de 29/11, dizendo que é de 29/11. Ganho: **X7 RISCO→OK e H4 3→6 = +3**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em produção durante a gravação, sem commit.** Confirmem antes o crédito da OpenAI e do LiveKit. Depois façam um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo**. O mesmo take serve para o vídeo. Ganho: **H1 6→7/8 = +1 a +2**. Se não der, o commit final troca a recomendação para **Só texto**, o que **evita H1 6→5**.
3. **Um único commit de README nos repositórios, entre 23h00 e 23h30. Depois, parar.** Ele deve:
   - trocar os comentários (web l.46, backend l.52 e mobile l.42) pelo link do vídeo e da prova de voz;
   - tirar o Keycloak da primeira tabela de *Comece por aqui* do web, deixando-o só em *Repositórios* e no rodapé;
   - se o vídeo não sair, apagar "e vídeo de apresentação" dos avisos do backend (l.8) e do mobile (l.25).

   Ganho: **S5 OK nos READMEs**, nenhuma promessa quebrada e o jurado não abre a submissão por um protótipo. Isso **protege H1/H4 de −1 por percepção**.

## Observações

- Desde 10h00, mais de dez pushes foram só de README, e cada um disparou deploy e duas rodadas de judge. O vídeo, que é o único item que desclassifica, continua sem link a 5h do prazo.
- O `/health` ainda mostra `6c01e0f`. O deploy de `08d97b2`, que é só README, deve trocar as tasks. Evitem novos pushes perto das 23h59 para não deixar a API reiniciando na hora da submissão.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis da Vercel e da AWS só se mexem pela configuração. Ponham alarme de custo e acompanhem o teto de 20 ligações por dia durante a avaliação.
- O `PLAN.md` continua com o *Demo path* vazio. Não pesa na nota, mas o roteiro da final precisa estar escrito antes de 12/12.
