# Judge: RODAR (projeto, final presencial), 2026-12-12 11:59

Gatilho: push na main de rodar-web bbcdbe5 por HenryFacens.
Repositórios avaliados: rodar-backend `c970cbd`, rodar-web `bbcdbe5`, rodar-mobile `10e2dfa`, rodar-keycloak `b9b5639`. Monorepo enviado na final: `rodarglobal/rodar@b0fd5f4` (`git ls-remote`, 12:00).

**Nota estimada: 27 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 1 RISCO (X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · **1 REGRESSÃO** (contato)

**Comparação com o relatório anterior** ([judge-20261212-1140](judge-20261212-1140.md), 28/40): a nota cai 1 ponto, em H1. Entrou só o `bbcdbe5` (web, 11:57, dentro da janela da final), com 8 arquivos (+13/−20):
- **Avanço:** o `public/sitemap.xml` agora lista só `/home` e `/llms.txt`. A contradição entre sitemap e `canonical` que o relatório das 11h40 apontava está resolvida. Conferi no ar: 2 URLs.
- **Avanço:** o `.claude/launch.json`, que é configuração local de editor, saiu do git, e o `.gitignore` passou a cobrir `.vscode/`, `*.iml` e `.DS_Store`.
- **REGRESSÃO:** o contato comercial trocou um gmail que funcionava por `contatorodar.global@rodar.com` em `HomeContact.tsx:7`, `staticContent.ts:15`, `home.ts:275,613`, no JSON-LD (`index.html:26`) e no e2e (`smoke.spec.ts:81`). Conferi às 12h00: `dig +short MX rodar.com` não devolve nada, e `https://rodar.com` responde 302 para `hugedomains.com/domain_profile.cfm?d=rodar.com`. O domínio está estacionado e à venda, não é do time. A mensagem do commit diz "domínio próprio", e isso não é verdade.
- **Novo risco de aderência (V2):** o monorepo enviado continua no `b0fd5f4`. Lá, `rodar-web/src/features/home/staticContent.ts:15` ainda tem o gmail, e o `sitemap.xml` tem 5 URLs (conferi pelo `raw.githubusercontent`). O link ao vivo, que já roda o `bbcdbe5`, mostra outro e-mail e outro sitemap. Às 11h40 os dois batiam. Agora não batem mais.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (11h57, `bbcdbe5`): **15/20**, porque H1 caiu de 8 para 7 pelo contato. Foi refeito agora sobre o HEAD. Aceito, e reproduzi o MX e o 302.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`): é anterior ao HEAD `c970cbd`, mas de lá para cá só mudaram o README, o `.idea` e o `.gitignore`, como já conferido às 11h40. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (30/11, `647743f`): é anterior ao HEAD `10e2dfa`, mas só mudaram o link do vídeo, o `.idea`, um `.pyc` e o `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não mudou. Mantenho a estimativa de **10/20**.

**Conferido às 12h00 (−03):** a `/home` respondeu 200 com TTFB de 182 ms e 21,3 kB. O `/llms.txt` respondeu 200 em 95 ms, e o `/sitemap.xml` tem 2 URLs. A voz não foi testada.

## Alertas

- **REGRESSÃO (contato comercial; H1 aqui, V1 no virtual): o e-mail do site não recebe mensagens.** O `rodar.com` não tem MX, publica `v=spf1 -all` e está à venda. Quem clicar no `mailto:` recebe a mensagem de volta. Três riscos:
  - quem comprar o domínio passa a receber os contatos do RODAR;
  - o JSON-LD `contactPoint` divulga esse endereço como canal de vendas;
  - o V3 e o júri humano podem ler "domínio próprio" como dado falso apresentado como real.

  **Corrijam antes de qualquer envio:** voltem ao gmail ou registrem e configurem (com MX) um domínio do time hoje. É 1 commit, 10 min, permitido até as 14h30.
- **RISCO V2 (aderência): o site no ar já não bate com o monorepo enviado.** O `b0fd5f4` tem o gmail e o sitemap antigo, e o site tem o `rodar.com` e o sitemap novo. Antes de gastar um crédito, levem o `bbcdbe5`, já com o contato corrigido, para o `rodar-web/` do monorepo. Se não forem reenviar, revertam o site para o estado do `b0fd5f4`.
- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes.
- **RISCO, X1 (histórico importado):** o monorepo veio por `git subtree`, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Precisa de humano, H1:** a voz não tem sessão real registrada desde 30/11. O `/health` não testa o crédito do provedor.
- **Ainda vale:** `rodar-web/README.md:42` diz que a fala na ligação da demo "não é gravada nem transcrita", mas o backend transcreve no canal `fala_demo`. Não mudou neste commit.
- **Fallback:** no HTML sem JavaScript, o H1 fica no `#rodar-texto`, escondido por `clip-path`. Tem o mesmo conteúdo da página visível, então **não é prompt injection**. Não é regressão.
- **STATUS desatualizado:** o `repos/rodar-web/STATUS.md` não registra o `bbcdbe5` e ainda diz "171 testes" (são 186). Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só mudaram o README e o `.idea`, conferido) |
| rodar-web | bbcdbe5 | 7 | 8 | **15** | `repos/rodar-web/score.md` (refeito agora; antes 16) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só mudaram o vídeo e o `.idea`/`.pyc`, conferido) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 5 | **Antes 6, e *precisa de humano*.** O caminho em texto segue no ar, ponta a ponta: home, painel DEMO com R$ 525, tour do app e OCOREN, com `/health` 200 às 11h4x. Desconto a regressão: o único canal comercial da página, `mailto:contatorodar.global@rodar.com`, leva a um domínio sem MX, e uma função que funcionava às 11h40 voltou a quebrar na mão de quem clica. A voz, o diferencial, continua sem sessão real desde 30/11. Com o contato corrigido, volta a **6**. Com a voz e a ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Mantém. O commit é limpo: tira um arquivo local, amplia o `.gitignore`, deixa o sitemap coerente com a `canonical` e atualiza o e2e junto. Contra ele, o e2e agora confirma um endereço que não funciona, e o e-mail está repetido em 5 lugares, sem constante única. Seguem as pendências antigas: a raiz do monorepo sem CI, o Keycloak não ligado ao backend, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas e o estado da demo em memória. A base continua a mesma: cerca de 515 testes no backend, 186 no web e 140 no mobile, OpenTofu/AWS, LiveKit Agents, SIP e SSE |
| H3 | Impacto | 8 | Mantém. O problema é o caminhão parado na doca, com aviso ao recebedor, estadia (Lei 11.442) e OCOREN, e as fontes são citáveis (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA: 91%). Está declarado "sem piloto". Não chega a 9 sem efeito medido com usuário real |
| H4 | Comunicação (apresentação na final) | 6 | Mantém, e *precisa de humano*: não vi o deck v2 nem o ensaio. Risco novo: se o pitch ou o deck disserem "domínio próprio" ou mostrarem `@rodar.com`, um jurado de growth checa em 10 s e a credibilidade da transparência, que é ponto forte, cai. Com a demo ao vivo e um fecho com resultado, vai a **7** |
| | **Total** | **27/40** | Passa dos 20, que já não contam na final. Vai de **25** (voz cai e contato quebrado) a **30** (contato corrigido, voz ao vivo e deck v2 sem contradição). No desempate, H1 vem primeiro |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Os primeiros commits são de 22/11 (backend, web e mobile) e 26/11 (keycloak). O monorepo importou o histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI de 21-22/11 está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork. O monorepo responde ao `ls-remote` anônimo |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), o exemplo em `demo.py:144`, o placeholder `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`) e `rodar-logo.svg`. O `contatorodar.global@rodar.com` não é dado pessoal, mas é um endereço de terceiro (ver Alertas) |
| X7 | Submissão até 30/11 | OK | O time está na final |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | O `bbcdbe5` é de 12/12 11:57, dentro da janela da final |
| X9 | Todos presentes na final | precisa de humano | Os quatro no local |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central. A dor é medida em horas e R$, não em saúde |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS.**
- X6, possíveis telefones ou CPF no backend, no web e no keycloak (no keycloak, falso positivo no SVG). Todos foram conferidos e são fictícios.
- README do keycloak: não tem seção de dependências e não separa o que é de terceiros.
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, links de demo e vídeo e declaração do simulado presentes. A submissão está encerrada e o congelamento terminou.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | **RISCO**: o monorepo `rodarglobal/rodar` está em `b0fd5f4`, e o site no ar já roda o `bbcdbe5`, que não está nele |
| S4 | Demo HTTPS no ar | OK: `/home` 200 com TTFB de 182 ms. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok (`title`, description, H1 e primeira dobra) |
| Site: fatos com fonte citável | ok (`HOME_SOURCES`, sem mudança) |
| Site: transparência sobre o fictício e "sem piloto" | ok no texto. Em risco: "domínio próprio" sem domínio contradiz essa transparência |
| Site: `llms.txt`, fallback e HTTP 200 | ok (`/llms.txt` 200 em 95 ms, `/home` com TTFB de 182 ms) |
| Site: contato comercial (fraqueza da tentativa 1, corrigida às 11h40) | **REGRESSÃO**: o `mailto:` aponta para um domínio sem MX |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok, nenhum código de produto mudou |
| Slides | não avaliado neste modo (use `/judge final`) |

## Maior retorno (até 14h30, e depois para o palco)

1. **Corrigir o contato agora:** voltar ao gmail do time ou usar um domínio registrado e com MX hoje, nos 5 lugares e no e2e, e tirar "domínio próprio" da mensagem e do pitch. Aproveitem o mesmo commit para corrigir o `README.md:42` ("nem transcrita"). **H1 5→6 = +1**, e a regressão do V1 sai. Leva 10 min e cabe na janela.
2. **Provar a voz em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz** e uma ligação real para o celular de alguém do time) e gravar a tela como reserva. Se aparecer `voz_indisponivel`, recarreguem o crédito, que é configuração e não commit. **H1 6→7 e H4 6→7 = +2.** Leva 10 min.
3. **Sincronizar o monorepo com o web corrigido e só depois rodar `/judge final` com o deck v2.** Reenviem só se a geral simulada passar de 6,81 + 0,3. O último envio é o que conta, mesmo se for pior. Depois do envio, não façam mais push. Sem isso, o V2 vê no site o que não está no código. Leva de 10 a 20 min e protege o 9,00 do V2.

## Observações

- Centralizem o e-mail numa constante só e gerem o `index.html` a partir dela, como já é feito com o FAQPage.
- O `Organization.description` do JSON-LD ainda descreve o time ("Time do Hack Brasil 2026…"), não o produto.
- O `Offer` diz R$ 100 por caminhão por mês, "em validação". Usem o mesmo preço no deck v2.
- Um domínio próprio de verdade (`.com.br` com MX) resolveria de uma vez o contato e o subdomínio `*.vercel.app`, que o V1 já desconta. Só façam isso se der para configurar e testar antes das 14h30.
