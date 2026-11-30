# Judge: RODAR (projeto), 2026-11-30 10:23

Gatilho: push na main de rodar-web 4d9ea6f por lucaslco1.
Repositórios avaliados (clonados em ../): rodar-backend 8988bcc, rodar-web 4d9ea6f, rodar-mobile 516e0af, rodar-keycloak 0a49e3a.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 ficou "precisa de humano" depois que a origem saiu dos READMEs) · Prazo: faltam cerca de 13h36 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-0944](judge-20261130-0944.md), 25/40): **a nota não muda.** Nos quatro repos entrou o mesmo par de commits, `chore/tira-unmute`, entre 10h17 e 10h21. São só textos (+9/−9 linhas no total):
- **backend `933556e` → `8988bcc`:** o README, na l.16, deixa de dizer "no hackathon UNMUTE by Agora". As tags `v1.0-entrega` a `v1.3-entrega` passam a ser descritas como "versões de 22/11/2026".
- **web `5a27acd` → `4d9ea6f`:** a mesma mudança no README e no rodapé da `/home` (`home.ts`, `footer.about` em pt-BR e en) e na landing estática de `docs/RODAR-telas`. O `repos/rodar-web/score.md` foi refeito às 10h21 sobre `4d9ea6f` e mantém **16/20**. Aceito, porque é do mesmo commit da HEAD.
- **mobile `97a5802` → `516e0af`** e **keycloak `de1817a` → `0a49e3a`:** só a linha do *Histórico* no README.

Nenhum comportamento, teste ou CI mudou. As notas por repo ficam como estavam.

**Conferido às 10h23 (-03):**
- **O deploy de `933556e` terminou.** `/health` 200, com `sha: "933556e"`, `banco_ok`, `sip_configurado` e `demo_ligacao` todos `true`. O merge `8988bcc` é só de README.
- A Vercel responde 200 em `/home`, `/demo` e `/mobile-web`.
- O README do mobile (l.31) aponta para `rodar-web-beta.vercel.app/mobile-web`, que responde 200, e não mais para o GitHub Pages, que dá 404. O RISCO S4 do `repos/rodar-mobile/score.md` antigo foi resolvido.
- Nenhum README tem o link do vídeo. O comentário de lembrete continua em backend l.44, web l.39 e mobile l.38.
- Não abri o tour nem fiz ligação, para não gastar crédito nem discar para um telefone real.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam cerca de 13h36.** Nenhum dos quatro READMEs tem o link, e o painel exige um. Os `tour.mp4` de 1 min não contam. Sem o vídeo, a submissão fica incompleta e o projeto é **desclassificado**.
- **X2/transparência: a origem no UNMUTE by Agora saiu dos quatro repos na véspera do prazo, e o histórico registra isso.** Pelas regras escritas, não é FALHA. O código é de 21–22/11, depois de 04/11 21h, os repos são de 22/11 e o histórico está completo. O `HACKATHON.md` também não proíbe trazer um projeto de outro evento. O problema está no que fica visível:
  - os quatro merges se chamam literalmente "traz chore/tira-unmute";
  - os commits antigos (2 no backend e 1 em cada um dos outros) continuam citando o UNMUTE;
  - as tags `v1.*-entrega` continuam no backend.
  Para um jurado que abre o `git log`, a remoção chama mais atenção do que a frase que foi tirada. Antes era uma declaração a favor do time, agora parece ocultação. *Precisa de humano:* decidam se mantêm a remoção e, havendo dúvida, perguntem em oi@hackbrasil.com antes das 23h59. O caminho de menor risco é devolver uma linha de origem num commit de README, o mesmo do link do vídeo.
- **H1: a voz ao vivo segue sem prova na versão publicada.** O deploy de `933556e` está no ar e o risco da migração caiu, mas nenhuma sessão real passou por ele. O `repos/rodar-web/STATUS.md` registra a voz sem crédito nos dois provedores. Um jurado que clicar em "ligar" vê o aviso `rodar.voz_indisponivel`. *Precisa de humano.*
- **Commits de texto durante a janela do vídeo.** O rodapé da `/home` mudou às 10h21. Se o vídeo já foi gravado, a diferença é pequena. Se ainda não foi, gravem sobre as HEADs atuais e não façam mais merges de código.
- **X6, ressalva que fica:** `/auth/sso` continua sem senha, e um visitante pode digitar o número de outra pessoa (até 3 por hora e 20 por dia no total). A ligação se anuncia como demonstração e a fala de quem atende não é gravada.
- **STATUS desatualizado:**
  - `repos/rodar-web/STATUS.md` (l.4 e l.122) diz que o rodapé "mantém a origem no UNMUTE by Agora", o que não é mais verdade desde `658b74a`.
  - `repos/rodar-mobile/STATUS.md` está em `7cc5f45` e ainda lista a demo no GitHub Pages.
  - `repos/rodar-mobile/score.md` é de 28/11 (`cd9f62e`), tem mais de 1 dia e é anterior à HEAD. Por isso, a nota do mobile abaixo é estimativa minha.
  - O rodar-keycloak não tem pasta em `repos/`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 8988bcc (no ar `933556e`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (09h42, `933556e`). Até a HEAD só o README mudou: aceito |
| rodar-web | 4d9ea6f | 8 | 8 | **16** | `repos/rodar-web/score.md` (10h21, mesmo commit da HEAD) |
| rodar-mobile | 516e0af | 7 | 7 | **14** | Estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, de 28/11. Desde então: o link da demo passou para a Vercel (200), e o e2e 20/20 de voz real continua só local |
| rodar-keycloak | 0a49e3a | 4 | 6 | **10** | Estimativa do judge projeto, conferida no clone. Só o README mudou desde 26/11. Faltam dependências, demo e a separação de terceiros |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web (`/home`, `/demo` e `/mobile-web`) e a API estão no ar, e o `/health` mostra `933556e` com o banco ok. A demo abre sem login, mostra os R$ 525 de estadia, reserva a rota para quem a abriu e trata a falta de voz com aviso. A voz é o diferencial, mas nenhuma sessão real passou pelo código publicado desde `9e38349`, e segundo o STATUS do web ela está sem crédito. O caminho em texto, de ponta a ponta e com as falhas tratadas, segura o 6. Com um tour e uma ligação registrados em `933556e`, sobe para 7-8 |
| H2 | Implementação técnica | 8 | Mantém. No backend, os tetos ficam no Postgres, o livro de uso guarda só HMAC, a chave usa `compare_digest` com teste negativo e a migração é encadeada. No web, `features/edi` está limpo, e a CI roda 184/184, lint, typecheck, build e e2e. No mobile, 140 testes. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais e bem usadas. Pesam contra o estado da demo em memória por processo, `MobileWebDemoPage.tsx` (1.237 linhas), `useTrip.ts` (cerca de 1.550 linhas) e a falta de teste de contrato do OCOREN entre web e backend |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. Há a conta em R$ por entrega e por frota e relatos de recebedores em Sorocaba e Itu. O OCOREN mostra a integração com o TMS que o ADR-0001 diz que vendemos. Não gravar a fala de quem atende é um bom argumento de LGPD. Não chega a 9 porque não há medição com usuário real nem piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. O material está pronto: a cena de abertura com R$ 525, as ligações 53 e 54 ("Doca 1 daqui 20 minutos") e o OCOREN. Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos, **só se o vídeo for submetido** (X7). Com o vídeo e a voz provada ao vivo, a nota provável é 30-31/40. Sem o vídeo, o projeto é desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 25-26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** (era OK com ressalva) | Pelas datas, o código é de depois da abertura. A declaração de onde ele nasceu (UNMUTE by Agora) saiu de todos os READMEs, e o rastro "tira-unmute" ficou no histórico. Ver *Alertas*. `hfoletto/edi-proceda` continua declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Os quatro são públicos e não são fork. Mantenham assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`), `+5511999999999` em `dispatch.ts`, o HTML de protótipo em `docs/RODAR-telas` e um falso positivo num SVG do keycloak. Ressalva: `/auth/sso` sem senha, dentro do teto |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Todo push faz deploy. De 01/12 a 12/12, nada de push nem merge. Crédito e tetos só pela configuração |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo de informação entre motorista, recebedor e CCO. Nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 11 RISCOS**.
- Nos quatro repos estão OK: X1, X3, X4, X7/X8 (main em dia), nenhum `.env` e nenhuma credencial versionada.
- Nenhum dos quatro READMEs tem o link do vídeo (4 RISCOS).
- Possíveis telefones no backend, no web e no keycloak: todos são placeholder ou falso positivo (3 RISCOS).
- No keycloak faltam a seção de dependências, o link da demo e a separação do que é de terceiros (3 RISCOS).
- Prazo: faltam 13h36 (1 RISCO).
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Frase sugerida: "Seu caminhão ficou 11h40 na doca. Agora isso tem registro e vira R$ de estadia." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links. Do jeito que está, ele tira nota de quem o abrir |
| S4 | Demo HTTPS no ar | **OK** (era OK com ressalva). Vercel 200 e `/health` em `933556e`, com tudo `true`. A voz ao vivo não está provada. No painel, usem `rodar-web-beta.vercel.app/home` ou `/demo`, e mantenham no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 13h36. Só entra o que evita a desclassificação e sobe H1 e H3, nesta ordem:

1. **Vídeo de até 3 min, com o link no painel e nos READMEs de backend (l.44), web (l.39) e mobile (l.38).** Gravem sobre as HEADs atuais e não esperem a voz voltar: se a sessão nova não sair, usem as ligações 53 e 54. Roteiro para um júri sem ninguém de logística:
   - uma frase sobre o caminhão parado na doca ("11h40 em média num CD de SP, até 10 dias no pior relato que ouvimos em Itu"), com a fonte na tela;
   - o painel em `/demo`, com os R$ 525;
   - a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - o fecho no OCOREN, a prova da espera que vai para o TMS e o embarcador.
   - Ganho: **H4 3→6 = +3** e **X7 RISCO→OK**. Sem o vídeo, a nota vira zero.
2. **Provar a voz em `933556e` hoje, sem commit.** O deploy já está no ar. Ponham crédito num dos provedores, com alarme e teto até 12/12. Façam um `POST /demo/tour` (confirma a migração `uso_demo`), um tour e uma ligação para o celular de alguém do time, e registrem `sha`, modelo, doca, previsão e despedida em `evidence/`. Ganho: **H1 6→8 = +2**, e o jurado que clicar em "ligar" ouve a voz.
3. **Um único commit de README por repo, depois do vídeo e antes das 23h59. Depois disso, parar.** Ele leva o link do vídeo e o da prova de voz. Se decidirem manter a origem declarada, a linha do UNMUTE volta no mesmo commit. Ganho: **S5 RISCO→OK** nos READMEs e o X2 sem ruído. Também protege H1 e H2 de um deploy quebrado na véspera.

## Observações

- **Sobre a remoção do UNMUTE.** Nenhuma nota muda por causa dela, e as regras escritas não a proíbem. Mas o júri (dados, produto, growth) lê o `git log`, e os nomes "tira-unmute" e "AvisAI" (agente, cabeçalhos `x-avisai-*`, banco `avisai_test`, realm `avisai`) continuam espalhados pelo código. Esconder a origem não funciona. Declarar a origem mostra transparência e não custa ponto. Se for perguntado na final, respondam com as datas (21–22/11, depois de 04/11) e o histórico completo.
- Entre 01/12 e 12/12, nenhum commit nos repositórios de código (X8). Tetos, crédito e tamanho da máquina só pela configuração na AWS e na Vercel.
- Se o tráfego da avaliação esgotar o teto de 20 ligações por dia, o júri recebe 429. Ajustem pela variável de ambiente, sem commit, se o custo permitir.
- O `PLAN.md` continua com o *Demo path* e as fases no modelo vazio. Não pesa na nota, mas o roteiro do vídeo e da final precisa estar escrito antes do congelamento.
- Chamem os relatos de campo de "relatos" em voz alta, porque um júri de dados pune número sem método. A final de 12/12 zera a nota online. Uma rota medida antes e depois levaria H3 a 9.
- Rodem `/registrar` em backend, web e mobile, e criem `repos/rodar-keycloak/` se ele for submetido. É commit em `rodar-ideas`, não em código.
