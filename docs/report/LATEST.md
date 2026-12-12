# Judge: RODAR (projeto, final presencial), 2026-12-12 11:40

Gatilho: push na main de rodar-web aa1bf7b por HenryFacens.
Repositórios avaliados: rodar-backend `c970cbd`, rodar-web `aa1bf7b`, rodar-mobile `10e2dfa`, rodar-keycloak `b9b5639`. Monorepo enviado na final: `rodarglobal/rodar@b0fd5f4` (conferido por `git ls-remote` e pela API do GitHub).

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 1 RISCO (X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4)

**Comparação com o relatório anterior** ([judge-20261212-1126](judge-20261212-1126.md), 28/40): a soma não muda. Entraram três commits hoje, todos depois das 10h, quando a janela da final abriu:
- `aa1bf7b` (web, 11:37): `title`, `meta description`, `canonical`, Open Graph, Twitter e JSON-LD; `robots.txt` e `sitemap.xml` passam a ser arquivos de verdade; a versão em texto ganha `header`, `nav`, `main` e `footer`; o contato sai do MOCK e vira `mailto:`.
- `d695d03` (backend, 11:29) e `ba5caf4` (mobile, 11:29): tiram `.idea/` e um `__pycache__/*.pyc` do git e atualizam o `.gitignore`. Nenhum código de produto mudou (`git show --stat`).

Esses commits atacam as fraquezas que o V1 (site) e o V2 (repositório) apontaram na tentativa 1. Não mudam o que o produto faz, e por isso H1-H4 ficam iguais.

**Correção sobre o relatório das 11h26:** ele marcava X8 como RISCO para commits feitos hoje. Pelo [HACKATHON.md › Final presencial](../../HACKATHON.md#final-presencial-1212), o código pode ser editado a partir das 10h de 12/12. Os três commits de hoje estão dentro da janela, então **X8 está OK**.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (11h38, `aa1bf7b`): **16/20**. Foi refeito nesta CI sobre o HEAD. Aceito.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`) é anterior ao HEAD `c970cbd`. Conferi: de lá até o HEAD só mudaram o README (`d931156`), a remoção do `.idea/` e o `.gitignore`. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (30/11, `647743f`) é anterior ao HEAD `10e2dfa`. Conferi: só mudaram o link do vídeo, a remoção do `.idea/` e de um `.pyc` e o `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não mudou. Mantenho a estimativa de **10/20**.

**Conferido às 11h4x (−03):**
- `/home` respondeu 200 em 116 ms, com 21 kB.
- O `/health` do backend (CloudFront) respondeu 200 em 103 ms, com `ok`, `banco_ok`, `livekit_configurada`, `sip_configurado`, `demo_ligacao` e `auth_obrigatoria` em `true` e `sha` `0ad28e5`. **Isso resolve a dúvida das 11h26:** o backend está no ar. A voz em si (crédito do LiveKit Inference ou da OpenAI) não foi testada.
- O monorepo `b0fd5f4` já tem os três commits de hoje: o `aa1bf7b` foi trazido de propósito, "para o código enviado bater com o site no ar". A árvore inteira tem 1.024 caminhos, não foi truncada e não tem nenhum `.idea`, `.DS_Store`, `node_modules` nem `__pycache__`. O risco de aderência que o `score.md` do web apontava está fechado.
- A raiz do monorepo continua sem `.github/`, então nenhuma CI roda no repositório enviado.

## Alertas

- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes. Uma falta só vale com justificativa aceita (item 8.5).
- **RISCO, X1 (histórico importado):** o monorepo importou o histórico por `git subtree`. Foi orientação da organização (Discord, 30/11). Levem o print da mensagem.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios separados têm de ficar públicos até 15/12, porque o site e o `llms.txt` apontam para o `rodar-web` separado.
- **Congelem depois do último envio.** Cada push no `rodar-web` publica outro site na Vercel. Se o link ao vivo mudar depois do envio que vale, o V2 passa a ver no site algo que não está no código avaliado. Depois do último crédito, nenhum push até o fim da avaliação.
- **V1, sinais de SEO que se contradizem:** o `sitemap.xml` lista `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` como páginas próprias, mas o `index.html` é um só e dá a todas a `canonical` `/home`, o mesmo `title` e o mesmo H1 (`index.html:7,9,15`). Um crawler lê "indexe estas URLs" e "elas são a /home" ao mesmo tempo.
- **V1, H1 escondido:** no HTML sem JavaScript, o H1 está no `#rodar-texto`, que fica escondido visualmente (`clip-path`). O conteúdo é o mesmo da página visível, então **não é prompt injection**. Um leitor estrito ainda pode marcar "H1 escondido".
- **V1, contato:** o contato agora é comercial (formulário que abre um `mailto:`), mas usa o gmail pessoal de um integrante, e o site continua num subdomínio `*.vercel.app`. Não é X6, porque o e-mail é do próprio time.
- **Ainda vale:** `rodar-web/README.md:42` diz que a fala na ligação "não é gravada nem transcrita", mas o backend transcreve no canal `fala_demo`. Se um jurado de dados perguntar, digam isso antes que ele leia.
- **Precisa de humano, H1:** a voz não foi provada desde 30/11, quando o crédito dos provedores tinha acabado. O `/health` não testa o crédito. Testem **Começar com voz** antes de gastar crédito e antes do palco.
- **STATUS desatualizado:** os `repos/*/STATUS.md` são de 28 a 30/11. Nenhum registra os commits de hoje (SEO, contato, limpeza do `.idea`). O de web diz 171 testes (são 186). Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só mudaram o README e o `.idea`, conferido) |
| rodar-web | aa1bf7b | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito agora sobre `aa1bf7b`) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só mudaram o link do vídeo e o `.idea`/`.pyc`, conferido) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém, e *precisa de humano*. O caminho em texto está no ar, ponta a ponta (home, painel DEMO com R$ 525, tour do app, OCOREN), e o backend agora foi conferido: `/health` responde 200 com banco, LiveKit e SIP configurados. O contato deixou de ser MOCK, e sai um item simulado. Não sobe porque a voz, o diferencial, não tem uma sessão real registrada desde 30/11. Com a voz e a ligação funcionando no palco, vai a **7**. Se só sobrar o modo DEMO, cai para **5** |
| H2 | Implementação técnica | 8 | Mantém. O código de produto é o mesmo: backend em camadas com cerca de 515 testes, Alembic e OpenTofu (ECS, RDS, CloudFront); web com 186 testes e e2e no Playwright; mobile com cerca de 140 testes e outbox offline; LiveKit Agents, SIP, SSE e OCOREN. A favor, hoje: sem `.idea` nem `.pyc` em nenhum repo, nem no monorepo, e o SEO do web foi feito com teste e documentação no mesmo commit. Não sobe para 9: a raiz do monorepo não tem CI, o Keycloak não se liga ao backend, `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas e o estado da demo fica em memória |
| H3 | Impacto | 8 | Mantém. O problema é o caminhão parado na doca, com aviso ao recebedor, estadia (Lei 11.442) e OCOREN. Os números têm fonte (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA 2025: 91%), e a conta fecha em R$ 525 por entrega. O site declara "relatos, não medições, sem piloto". Não chega a 9 sem efeito medido com usuário real. Risco para o pitch: os 91% sem o recorte e a dúvida "quem fica com os R$ 525" |
| H4 | Comunicação (apresentação na final) | 6 | *Precisa de humano.* Não vi o deck v2 de 14 slides nem o ensaio. Pelo que `docs/final/tentativa-1.md` registra, ele acrescenta validação de campo, quem usa e quem paga, custo e retorno, mercado e "por que agora", equipe e concorrência, e troca "provar" por "registrar". Isso ataca as contradições e lacunas que derrubaram o V3 para 4,14. Fica em 6 até alguém ver a demo ao vivo no pitch e um fecho com resultado, e não com a URL. Com isso, vai a **7** |
| | **Total** | **28/40** | Passa dos 20, que já não contam. Vai de **26** (voz cai, demo só em print) a **30** (voz ao vivo e deck v2 sem contradição). No desempate, H1 vem primeiro: a voz no palco é o que mais pesa |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Os primeiros commits são de 22/11 (backend, web, mobile) e 26/11 (keycloak). O monorepo importou esse histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI de 21-22/11 está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork (`check-rules`), e o monorepo respondeu ao `ls-remote` anônimo |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), o exemplo de mensagem em `demo.py:144`, o placeholder `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`) e `rodar-logo.svg`. O e-mail de contato é do próprio time. Na ligação ao vivo, usem só o celular de quem aceitou atender |
| X7 | Submissão até 30/11 | OK | O time está na final |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | O último commit antes de hoje é de 30/11 23:09. Os de hoje são das 11:29-11:37, dentro da janela da final |
| X9 | Todos presentes na final | precisa de humano | Os quatro no local |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central. A história do pai é a porta de entrada, mas a dor é horas e R$, não saúde |

Resumo do `sh scripts/check-rules.sh` (`/tmp/check-rules.txt`): **0 FALHAS e 5 RISCOS.**
- X6, possíveis telefones ou CPF: backend, web e keycloak (o keycloak é um falso positivo no SVG do logo). Todos foram conferidos e são fictícios.
- README do keycloak: falta uma seção de dependências e falta separar o que é de terceiros.
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, e links de demo e vídeo e a declaração do simulado em todos. O prazo de submissão está encerrado e o congelamento terminou.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: monorepo `rodarglobal/rodar`, sincronizado em `b0fd5f4` |
| S4 | Demo HTTPS no ar | OK: `/home` 200 em 116 ms e backend `/health` 200. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok, e melhor: agora está também no `title`, na description e no H1 |
| Site: fatos com fonte citável | ok (`HOME_SOURCES`, sem mudança) |
| Site: transparência sobre fictício e sem piloto | ok (README *O que é simulado* atualizado, rodapé "dados fictícios") |
| Site: `llms.txt`, fallback e HTTP 200 | ok, e `robots.txt` e `sitemap.xml` deixaram de devolver o HTML da SPA |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok: nenhum código removido, só o `.idea` e o `.pyc` |
| Slides | não avaliado neste modo (use `/judge final`) |

Nenhuma REGRESSÃO.

## Maior retorno (até 14h30, e depois para o palco)

1. **Provar a voz agora, antes de gastar crédito e antes do palco.** Em aba anônima, abram `/dashboard/mobile-demo`, cliquem em **Começar com voz** e façam uma ligação real para o celular de alguém do time. Se aparecer `voz_indisponivel`, recarreguem o LiveKit Inference ou a OpenAI (configuração, não commit). Gravem a tela como reserva. No palco, a demo ao vivo substitui o print. **H1 6→7 e H4 6→7 = +2** (e evita H1 6→5).
2. **Acertar o `sitemap.xml` antes do próximo envio:** deixar só `/home` (e o `/llms.txt`), ou gerar no build `title`, `canonical` e `og:url` por rota. Leva de 10 a 40 min e tira o sinal contraditório que o V1 lê. Na mesma passada, corrijam o `README.md:42` ("nem transcrita"). Sincronizem o monorepo e congelem. **V1 +0,5 a +1 na geral virtual (÷3). H1-H4 não mudam.**
3. **Antes de reenviar, rodar `/judge final` com o deck v2.** Os commits de hoje e o deck v2 atacam as fraquezas da tentativa 1 (V1: SEO, robots e contato; V2: `.idea`; V3: mercado, GTM, equipe e a contradição "provar"). Só vale reenviar se a geral simulada subir pelo menos 0,3 sobre 6,81. O último envio é o que conta, mesmo se for pior. No pitch, fechem com o resultado (R$ 525 por entrega, R$ 113 mil por mês numa frota de 50, piloto de 4 semanas). **H4 6→7 = +1.**

## Observações

- O `Organization.description` do JSON-LD descreve o time ("Time do Hack Brasil 2026..."), não o produto. A frase da `meta description` serve melhor ao GEO.
- O `Offer` do JSON-LD diz R$ 100 por caminhão por mês, "em validação". Confiram se o deck v2 usa o mesmo preço: um preço diferente entre o site e os slides é contradição para o V3.
- A falta de prova social com nome (piloto, LOI, depoimento) segue como o limite do V1 e do V3, e não se resolve com código.
- O `/health` informa o `sha` `0ad28e5`. O código do backend em produção é o mesmo do HEAD, porque de lá para cá só mudaram o README e o `.idea`.
