# Judge: RODAR (projeto), 2026-11-30 16:52

Gatilho: push na main de rodar-backend 8dcf944 por HenryFacens. Repositórios avaliados: rodar-backend 6c01e0f, rodar-web 75fd987, rodar-mobile e34b390, rodar-keycloak 0a49e3a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 7h07 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1643](judge-20261130-1643.md), 25/40): **a nota não muda.** Entre 16h45 e 16h50 entraram só commits de README:
- **web `d8041b4` → `75fd987`** e **mobile `a25e1d1` → `e34b390`** (+1/−1 cada): a frase do topo virou a frase da submissão: "O RODAR é uma plataforma com um agente de voz com IA que conecta motorista, recebedor e a central de operações da transportadora (CCO), para que o caminhão não fique parado de graça."
- **backend `2deeb15` → `6c01e0f`** (+7/−3): a mesma frase, mais a tabela de repositórios com o rodar-web primeiro e o time completo (backend com Lucas e Eduardo). `repos/rodar-backend/score.md` foi refeito às 16h51 sobre `6c01e0f` e mantém **16/20**. Aceito, porque é do mesmo commit da HEAD.
- **keycloak:** sem commit novo.

Nenhum comportamento, teste ou CI mudou. A frase nova é melhor que a anterior para um júri sem ninguém de logística, porque diz o resultado ("o caminhão não fique parado de graça") e não só o que o produto é. Mesmo assim, ela não muda nota: H4 é o vídeo, e H3 já contava com o mesmo enquadramento.

**Conferido às 16h52 (-03):**
- A Vercel deu 200 em `/home`, `/dashboard` e `/dashboard/mobile-demo`. Como é SPA, isso prova que o site está no ar, não que as telas renderizam.
- `/health` deu `ok`, `banco_ok`, `sip_configurado`, `demo_ligacao` e `llm_upstream`, todos `true`, com `sha: "d53739f"`. O código de `d53739f` é igual ao da HEAD `6c01e0f`, porque depois dele só mudou o README.
- **Os três READMEs continuam sem o link do vídeo.** Há apenas comentários de lembrete: web l.45, backend l.51 e mobile l.42.
- O `evidence/` do backend continua com `demo-ao-vivo-2026-11-29.md` como a última sessão real de voz. Não há sessão registrada no código publicado.
- Não abri o tour nem fiz ligação, para não gastar crédito nem discar para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 7h07.** Nenhum README tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**. O OK do `check-rules.sh` no rodar-web é **falso positivo**: ele achou o comentário HTML da l.45 ou os `tour.mp4`.
- **Promessa nos READMEs que hoje não se cumpre:** os avisos do backend (l.8) e do mobile (l.25) dizem que o rodar-web tem o "vídeo de apresentação", e ele não tem. Se o vídeo não sair, apaguem essa frase no commit final.
- **H1: a porta de entrada é a voz, e a voz não está provada na versão publicada.** Os READMEs mandam o jurado para `/dashboard/mobile-demo` com **Começar com voz**. Pelo `repos/rodar-backend/STATUS.md` (l.6, l.133), o crédito do LiveKit Inference acabou e a reserva na OpenAI respondia `credit_balance_exhausted` às 09h08. O crédito novo não foi reconferido. Se faltar crédito, o primeiro clique do jurado mostra o aviso de voz indisponível: **H1 6→5**. *Precisa de humano.*
- **O modo LIVE do painel não foi testado na URL pública.** Depende da `VITE_API_BASE_URL` na Vercel, que fica fora do git. *Precisa de humano.*
- **X2, sem mudança:** a origem no UNMUTE by Agora saiu dos READMEs, e os merges "tira-unmute" ficaram no histórico. Pelas regras escritas não é FALHA, mas a remoção chama mais atenção que a frase. *Precisa de humano.*
- **X6, ressalva que fica:** `/auth/sso` continua sem senha, e um visitante pode digitar o número de outra pessoa, dentro do teto (3 por hora e 20 por dia no total). A ligação se anuncia como demonstração.
- **STATUS desatualizado:**
  - `repos/rodar-web/STATUS.md` está em `75fd987`, em dia;
  - `repos/rodar-backend/STATUS.md` está em `8988bcc`, o que basta, porque até `6c01e0f` só mudou o README. Mas ele não descreve a blindagem como entrega com prova de voz;
  - `repos/rodar-mobile/STATUS.md` está em `7cc5f45` e ainda lista o GitHub Pages como entregue;
  - `repos/rodar-mobile/score.md` é de 28/11 (`cd9f62e`): tem mais de 1 dia e é anterior à HEAD, então a nota do mobile abaixo é estimativa minha. Desde aquele commit só mudou o README.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 6c01e0f (no ar `d53739f`, mesmo código) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (16h51, mesmo commit da HEAD) |
| rodar-web | 75fd987 | 8 | 8 | **16** | `repos/rodar-web/score.md` (16h41, `d8041b4`). Até a HEAD, só a frase do README: aceito |
| rodar-mobile | e34b390 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e` (28/11). Depois dele, só o README mudou: o link da demo saiu do GitHub Pages (404) e foi para a Vercel (200). O e2e 20/20 de voz real só rodou localmente |
| rodar-keycloak | 0a49e3a | 4 | 6 | **10** | Estimativa do judge projeto, sem commit novo. Faltam dependências, demo, vídeo e a separação de terceiros |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar, com banco e telefonia configurados no `/health`. A demo abre sem login, mostra os R$ 525 de estadia no primeiro segundo, reserva a rota para quem a abriu, avisa quando a voz falta e trata os erros do OCOREN. O caminho em texto, de ponta a ponta, segura o 6. A voz é o diferencial e é a porta de entrada recomendada nos READMEs, mas não tem sessão real registrada na versão publicada, e o crédito não foi reconferido. Com um tour e uma ligação registrados hoje, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém, porque o código não mudou. No backend: camadas separadas, mais de 500 testes, tetos no Postgres e migração encadeada. No web: 184 testes, lint, typecheck, build e e2e com Playwright na CI, e `features/edi` isolado. No mobile: 140 testes e um e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais e bem usadas. Pesam contra o estado da demo em memória por processo, `MobileWebDemoPage.tsx` (cerca de 1.200 linhas), `useTrip.ts` (cerca de 1.550) e a falta de teste de contrato do OCOREN entre web e backend |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ por entrega e por frota, além de relatos de recebedores em Sorocaba e Itu. O OCOREN materializa a integração com o TMS. A frase nova ("para que o caminhão não fique parado de graça") traduz bem a dor para quem não é de logística. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs têm porta de entrada única, glossário e agora uma frase de apresentação clara, mas o critério é o vídeo. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 25-26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Pelas datas, o código é de depois da abertura. A origem (UNMUTE by Agora) saiu dos READMEs, e o rastro "tira-unmute" ficou no histórico. `hfoletto/edi-proceda` continua declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` e `carlos@rotasul.test` (`seed.py`), `+5511999999999` (`dispatch.ts`, protótipo em `docs/RODAR-telas`), além de um falso positivo no SVG do keycloak. Ressalva: `/auth/sso` sem senha, dentro do teto |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam cerca de 7h07 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | A main está em dia com o remote nos quatro. Todo push faz deploy. De 01/12 a 12/12, nada de push nem merge |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4: Jeferson, Henry, Lucas e Eduardo. A tabela nova do backend cita os quatro. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo de informação entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos estão OK: X1, X3, X4, X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- O backend e o mobile não têm o link do vídeo no README. O OK do web é falso positivo (ver *Alertas*).
- Possíveis telefones no backend e no web: todos fictícios ou placeholder.
- No keycloak faltam dependências, demo, vídeo e a separação de terceiros, e há um falso positivo num SVG.
- Prazo: faltam 7h07.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. A frase do topo dos READMEs serve. Uma versão mais curta para o painel: "O caminhão para 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam web (principal), backend e mobile. O keycloak, do jeito que está, tira nota de quem o abrir: não submetam |
| S4 | Demo HTTPS no ar | **OK.** A Vercel e o backend respondem 200. No painel, usem `rodar-web-beta.vercel.app/home` como link principal, porque funciona sem voz. A voz ao vivo não está provada |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 7h07. Só entra o que evita a desclassificação e o que sobe H1 e H3.

1. **Parar de mexer em README e gravar o vídeo de até 3 min agora.** Publiquem no YouTube sem login e ponham o link no painel. Não esperem a voz: se a sessão nova falhar, usem a gravação das ligações de 29/11 e digam no vídeo que é a sessão de 29/11. Roteiro para um júri sem ninguém de logística:
   - uma frase sobre o caminhão parado ("11h40 em média num CD de SP"), com a fonte na tela;
   - o painel com os R$ 525 de estadia;
   - a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - o fecho no OCOREN, a prova da espera que vai para o TMS.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em produção hoje, sem commit.** Abram `/dashboard/mobile-demo`, escolham **Começar com voz**, façam um tour e uma ligação para o celular de alguém do time e testem **Conectar ao modo ao vivo**. Antes, confirmem o crédito da OpenAI e do LiveKit e ponham alarme de custo até 12/12. Gravem esse tour, porque ele serve também para o vídeo. Ganho: **H1 6→8 = +2**. Se não funcionar, troquem "Começar com voz" por **Só texto** no commit final: isso **evita H1 6→5**.
3. **Um único commit de README nos três repos, depois do vídeo e antes das 23h30. Depois, parar.** Ele deve:
   - trocar os comentários (web l.45, backend l.51, mobile l.42) pelo link do vídeo;
   - apontar para a prova de voz do item 2;
   - se o vídeo não sair, tirar "e vídeo de apresentação" dos avisos do backend (l.8) e do mobile (l.25).
   - Ganho: **S5 OK nos READMEs**, nenhuma promessa quebrada e nenhum deploy de código na véspera.

## Observações

- Nas últimas 7 horas entraram oito pushes só de README (hub, frase, tabela do time), e cada um disparou deploy e duas rodadas de judge. Cada um ajuda pouco. O vídeo, que é o único item que desclassifica, continua sem dono visível. Daqui em diante, cada commit de README custa tempo de gravação.
- A tabela nova do backend nomeia os quatro integrantes. É bom para o X9, e só precisa bater com o painel.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis da Vercel e da AWS só pela configuração. As 20 ligações por dia podem se esgotar na avaliação e mostrar 429 ao júri: ajustem pela variável de ambiente, se o custo permitir.
- O `PLAN.md` continua com o *Demo path* no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar rodar-mobile`: o STATUS dele ainda lista o GitHub Pages. É commit em `rodar-ideas`, não em código, então não esbarra no X8.
