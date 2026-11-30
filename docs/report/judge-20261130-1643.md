# Judge: RODAR (projeto), 2026-11-30 16:43

Gatilho: push na main de rodar-web d8041b4 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 2deeb15, rodar-web d8041b4, rodar-mobile a25e1d1, rodar-keycloak 0a49e3a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 7h16 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1023](judge-20261130-1023.md), 25/40): **a nota não muda.** Às 16h41 entrou o mesmo par de commits `docs/readme-hub` em três repos. Os três mudam só o `README.md`:
- **web `4d9ea6f` → `d8041b4`** (+25/−5): ganhou a seção **"Comece por aqui"**, que declara o rodar-web como repositório principal. Ela traz uma tabela com os papéis dos três repos e outra com os links no ar e o que esperar de cada um. O `repos/rodar-web/score.md` foi refeito às 16h41 sobre `d8041b4` e mantém **16/20**. Aceito, porque é do mesmo commit da HEAD.
- **backend `8988bcc` → `2deeb15`** (+10/−3) e **mobile `516e0af` → `a25e1d1`** (+9/−5): um aviso no topo aponta para o rodar-web. Os links de demo trocam `/demo` e `/mobile-web` por `/dashboard/mobile-demo` ("com voz") e acrescentam o backend em produção.
- **keycloak:** sem commit novo.

Nenhum comportamento, teste ou CI mudou.

**Conferido às 16h43 (-03):**
- A Vercel deu 200 em `/home`, `/demo`, `/dashboard`, `/dashboard/mobile-demo` e `/mobile-web`, e o CloudFront deu 200 em `/docs`. Como é SPA, isso prova que o site está no ar, não que as telas renderizam.
- `/health` deu `ok`, `banco_ok`, `sip_configurado`, `demo_ligacao` e `llm_upstream`, todos `true`, com `sha: "8988bcc"`. O deploy de `2deeb15` (só README) ainda não tinha terminado, e não faz diferença.
- **Os três READMEs continuam sem o link do vídeo.** O que existe são comentários de lembrete em backend l.47, web l.45 e mobile l.42.
- Não há prova nova de voz: o `evidence/` do backend continua com `demo-ao-vivo-2026-11-29.md` como a última sessão real.
- Não abri o tour nem fiz ligação, para não gastar crédito nem discar para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 7h16.** Nenhum README tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**. O `check-rules.sh` marca OK no rodar-web, mas é **falso positivo**: ele achou o comentário HTML da l.45 ou os `tour.mp4`.
- **Promessa nova nos READMEs, que hoje não se cumpre.** Os avisos do backend (l.6) e do mobile (l.25) dizem que o rodar-web tem o "vídeo de apresentação". Ele não tem. Se o vídeo não sair, apaguem essa frase no mesmo commit final. Um jurado que segue o link e não acha o vídeo perde confiança no resto.
- **H1: a porta de entrada agora é a voz, e a voz não está provada na versão publicada.** Os três READMEs mandam o jurado para `/dashboard/mobile-demo` e pedem **Começar com voz**. Mas nenhuma sessão real passou pelo código no ar (`933556e`/`8988bcc`). O `repos/rodar-backend/STATUS.md` (l.130) diz que o crédito do LiveKit Inference acabou e que a voz depende da reserva na OpenAI. Se a reserva também falhar, o primeiro clique do jurado mostra `rodar.voz_indisponivel`: **H1 6→5**. *Precisa de humano.*
- **O modo LIVE do painel não foi testado na URL pública.** O README promete "Conectar ao modo ao vivo", que depende da `VITE_API_BASE_URL` na Vercel, fora do git. *Precisa de humano.*
- **X2, sem mudança:** a origem no UNMUTE by Agora saiu dos READMEs às 10h21, e os merges "tira-unmute" ficaram no histórico. Pelas regras escritas, não é FALHA, mas a remoção chama mais atenção que a frase. *Precisa de humano.* Ver o relatório das 10h23.
- **X6, ressalva que fica:** `/auth/sso` continua sem senha, e um visitante pode digitar o número de outra pessoa (até 3 por hora e 20 por dia no total). A ligação se anuncia como demonstração.
- **STATUS desatualizado:**
  - `repos/rodar-web/STATUS.md` está em `4d9ea6f` e diz que a demo publicada roda no modo Demo. Isso contradiz o README novo (seletor LIVE, backend ligado).
  - `repos/rodar-mobile/STATUS.md` está em `7cc5f45` e ainda lista o GitHub Pages.
  - `repos/rodar-backend/STATUS.md` está em `8988bcc`, o que basta, porque `2deeb15` é só README.
  - `repos/rodar-mobile/score.md` é de 28/11 (`cd9f62e`), tem mais de 1 dia e é anterior à HEAD, então a nota do mobile abaixo é estimativa minha.
  - O rodar-keycloak não tem pasta em `repos/`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 2deeb15 (no ar `8988bcc`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (09h42, `933556e`). Até a HEAD só o README mudou: aceito |
| rodar-web | d8041b4 | 8 | 8 | **16** | `repos/rodar-web/score.md` (16h41, mesmo commit da HEAD) |
| rodar-mobile | a25e1d1 | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, de 28/11. Desde então só mudou o README: o link da demo foi para a Vercel (200) e agora para `/dashboard/mobile-demo`. O e2e 20/20 de voz real continua só local |
| rodar-keycloak | 0a49e3a | 4 | 6 | **10** | Estimativa do judge projeto, sem commit novo. Faltam dependências, demo, vídeo e a separação de terceiros |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web (5 rotas) e a API estão no ar, com banco e telefonia configurados no `/health`. A demo abre sem login, mostra os R$ 525 de estadia no primeiro segundo, reserva a rota para quem a abriu, trata a falta de voz com aviso e tem o OCOREN com os erros tratados. A seção "Comece por aqui" diminui a chance de o jurado se perder, mas não muda a execução. A voz, que é o diferencial e agora a porta de entrada recomendada, não tem sessão real registrada na versão publicada. O caminho em texto, de ponta a ponta, segura o 6. Com um tour e uma ligação registrados hoje, sobe para 7-8 |
| H2 | Implementação técnica | 8 | Mantém, porque o código não mudou. No backend, os tetos ficam no Postgres, o livro de uso guarda só HMAC, a chave usa `compare_digest` com teste negativo e a migração é encadeada. No web, `features/edi` está isolado, e a CI roda 184 testes, lint, typecheck, build e e2e com Playwright. No mobile, 140 testes e um e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais e bem usadas. Pesam contra o estado da demo em memória por processo, `MobileWebDemoPage.tsx` (cerca de 1.200 linhas), `useTrip.ts` (cerca de 1.550) e a falta de teste de contrato do OCOREN entre web e backend |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ por entrega e por frota e relatos de recebedores em Sorocaba e Itu. O OCOREN materializa a integração com o TMS que o ADR-0001 diz que vendemos. O glossário do README ajuda um júri sem ninguém de logística. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs ficaram mais fáceis de seguir (porta de entrada única, glossário, o que esperar de cada link), mas o critério é o vídeo. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 25-26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Pelas datas, o código é de depois da abertura. A origem (UNMUTE by Agora) saiu dos READMEs, e o rastro "tira-unmute" ficou no histórico. `hfoletto/edi-proceda` continua declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001`/`carlos@rotasul.test` (`seed.py`), `+5511999999999` (`dispatch.ts`), o protótipo em `docs/RODAR-telas` e um falso positivo no SVG do keycloak. Ressalva: `/auth/sso` sem senha, dentro do teto |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam cerca de 7h16 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | A main está em dia com o remote nos quatro. Todo push faz deploy. De 01/12 a 12/12, nada de push nem merge |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo de informação entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos estão OK: X1, X4, X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- O backend e o mobile não têm o link do vídeo no README. O OK do web é falso positivo, ver *Alertas*.
- Possíveis telefones no backend e no web: todos fictícios ou placeholder.
- No keycloak faltam dependências, demo, vídeo e a separação de terceiros, e há um falso positivo num SVG.
- Prazo: faltam 7h16.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro e vira R$ de estadia." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam web (principal), backend e mobile. O keycloak, do jeito que está, tira nota de quem o abrir: não submetam |
| S4 | Demo HTTPS no ar | **OK.** As 5 rotas da Vercel e o backend respondem 200. No painel, usem `rodar-web-beta.vercel.app/home` como link principal, que funciona sem voz. A voz ao vivo não está provada |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 7h16. Só entra o que evita a desclassificação e sobe H1 e H3.

1. **Gravar o vídeo de até 3 min agora, sobre as HEADs atuais, publicar no YouTube sem login e pôr o link no painel.** Não esperem a voz: se a sessão nova falhar, usem a gravação das ligações de 29/11. Roteiro para um júri sem ninguém de logística:
   - uma frase sobre o caminhão parado ("11h40 em média num CD de SP"), com a fonte na tela;
   - o painel com os R$ 525 de estadia;
   - a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - o fecho no OCOREN, a prova da espera que vai para o TMS.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em produção hoje, sem commit.** Abram `/dashboard/mobile-demo`, escolham **Começar com voz**, façam um tour e uma ligação para o celular de alguém do time e testem **Conectar ao modo ao vivo**. Se a reserva da OpenAI responder, ponham teto e alarme de custo até 12/12. Gravem esse tour: ele serve também para o vídeo. Ganho: **H1 6→8 = +2**. Se não funcionar, troquem a recomendação "Começar com voz" por **Só texto** no commit final, o que **evita H1 6→5**.
3. **Um único commit de README nos três repos, depois do vídeo e antes das 23h30. Depois, parar.** Ele deve:
   - trocar os comentários (web l.45, backend l.47, mobile l.42) pelo link do vídeo;
   - apontar para a prova de voz do item 2;
   - se decidirem, devolver a linha de origem (X2).
   - Se o vídeo não sair, tirem a frase "e vídeo de apresentação" dos avisos de backend (l.6) e mobile (l.25).
   - Ganho: **S5 OK nos READMEs**, nenhuma promessa quebrada e nenhum deploy de código na véspera.

## Observações

- A mudança para o rodar-web como hub é boa para um jurado de produto ou de dados: há uma porta de entrada, cada link diz o que esperar e o glossário vem antes do jargão. Ela não pontua sozinha, mas diminui a chance de o jurado abrir `/login` e desistir.
- O risco que a mudança cria é concentrar a primeira impressão na voz, que é a parte menos provada. Um bom hub com o primeiro clique quebrado é pior que um hub sem promessa.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis da Vercel e da AWS só pela configuração. Os 20 ligações por dia podem se esgotar na avaliação e mostrar 429 ao júri: ajustem pela variável de ambiente, se o custo permitir.
- O `PLAN.md` continua com o *Demo path* no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Rodem `/registrar` em web e mobile (o STATUS deles contradiz os READMEs novos) e decidam no painel se o keycloak entra. É commit em `rodar-ideas`, não em código, então não esbarra no X8.
