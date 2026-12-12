# Judge: rodar-web, 2026-12-12 11:57

Gatilho: push na main de rodar-web bbcdbe5 por HenryFacens. Commit avaliado: bbcdbe5.

**Nota do repo: 15 / 20** (H1+H2)

Desde o último score (`aa1bf7b`, 16/20, 11:38) entrou um commit, `bbcdbe5` (12/12, 11:57 BRT, dentro da janela da final). São 8 arquivos (+13/−20):

- `public/sitemap.xml` passa a listar só `/home` e `/llms.txt`. Saem `/dashboard`, `/dashboard/mobile-demo` e `/mobile-web`, que canonizavam para `/home`. Isso resolve a contradição de SEO apontada no score anterior.
- Sai do git o `.claude/launch.json`, uma configuração local de editor. O `.gitignore` passa a ignorar `.claude/launch.json`, `.claude/settings.local.json`, `.vscode/`, `*.iml` e `.DS_Store`.
- **O contato comercial troca `h3nry.almeida@gmail.com` por `contatorodar.global@rodar.com`** em `HomeContact.tsx:7`, `staticContent.ts:15`, `home.ts:275,613`, no `contactPoint` do JSON-LD (`index.html:26`) e no e2e (`tests-e2e/smoke.spec.ts:81`). A mensagem do commit diz "domínio próprio".

**Conferido agora (11:58):**

- `npm ci` ok, `npm test` **186/186**, `npm run lint` limpo (183 arquivos), `npm run build` ok. Continua o aviso de chunk acima de 500 kB.
- A produção (Vercel) já roda o `bbcdbe5`. `/home` responde 200 com TTFB de 285 ms e 21 kB. `/sitemap.xml` tem 319 B, só com as 2 URLs, e `/robots.txt` 79 B, `/llms.txt` 14 kB e `/og.png` 68 kB, todos 200. O e-mail novo aparece 3 vezes no HTML e na linha 165 do `/llms.txt`.
- **`rodar.com` não é do time e não recebe e-mail.** `dig MX rodar.com` não devolve nenhum registro, só o SOA do NameBright. O TXT é `v=spf1 -all` mais uma verificação da Afternic, e `https://rodar.com` responde 302 para `hugedomains.com/domain_profile.cfm?d=rodar.com`. É um domínio estacionado e à venda.
- Nada de `.idea`, `.DS_Store`, `node_modules` ou `.env` no git. Ficou versionado o `.claude/skills/registrar/SKILL.md`, que é ferramenta do time e não arquivo local.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- S4/S5: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros.
- X6: nenhum `.env` nem credencial. O RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`, que são o placeholder E.164 `+5511999999999`, portanto fictício: OK.
- X7/X8: OK. A submissão está encerrada e o congelamento acabou às 10h de 12/12.

## Alertas

- **REGRESSÃO (contato comercial, ponto do V1 e do H1): o e-mail novo não existe.** Os registros de `rodar.com` (sem MX, `v=spf1 -all`, redirecionamento para a HugeDomains) mostram que o domínio não é do time. Quem escrever para `contatorodar.global@rodar.com` recebe a mensagem de volta. Antes, o gmail funcionava. Na prática, o site passa a ter um contato que não funciona e afirma ter um "domínio próprio" que não existe. Isso é pior que o gmail e também pior que o MOCK antigo, que pelo menos não prometia nada. Três riscos:
  1. Um jurado ou investidor que clicar não recebe resposta.
  2. Se alguém comprar `rodar.com`, passa a receber os contatos do RODAR.
  3. O V3 pode ler "domínio próprio" como dado falso apresentado como real.

  O `site` continua em `rodar-web-beta.vercel.app`, então nem a URL nem o `canonical` combinam com o e-mail. **Corrijam antes do próximo envio:** voltem ao gmail, que funciona, ou usem um domínio que o time registre e configure (MX) hoje. São 5 a 10 min e um commit, permitido na janela da final.
- **Precisa de humano (V2, aderência): o monorepo `rodarglobal/rodar` tem de receber `aa1bf7b` e `bbcdbe5` antes de gastar um crédito.** O link ao vivo já mostra os dois commits. Se o `rodar-web/` do monorepo continuar no `559ca8a`, o Devin encontra SEO, `sitemap.xml` e contato no site que não estão no código enviado. Não li o monorepo, porque o modo repositório não abre os outros repos.
- **Resolvido: o sitemap não se contradiz mais com a `canonical`.** Continua valendo que o `title` e o H1 da versão em texto são os mesmos em todas as rotas da SPA. Agora, porém, as rotas do painel não são oferecidas ao crawler, e o efeito é pequeno.
- **No HTML sem JavaScript, o H1 continua dentro de um bloco escondido visualmente** (`clip-path:inset(50%)` em `#rodar-texto`). É fallback com o mesmo conteúdo da página e **não é prompt injection**. Já existia antes, então não é regressão.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` registra o `aa1bf7b` e diz que "falta domínio próprio". Não registra o `bbcdbe5`. As linhas 83 e 85 ainda dizem "171 testes" (são 186). Quem corrige é o time, com `/registrar rodar-web`, e deve registrar que `rodar.com` não é do time.
- **Pontos fortes conferidos.** Continuam no ar a proposta de valor no `title`, no H1 e na primeira dobra, as fontes (`HOME_SOURCES`), a transparência (README *O que é simulado* e "Dados de demonstração fictícios"), o `/llms.txt` (200, Markdown), o fallback em texto e o HTTP 200 rápido. A única regressão é o contato.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | O site está no ar com o `bbcdbe5`, e os 6 endereços conferidos respondem 200. O sitemap ficou correto. Desce de 8 porque o único canal comercial da página, o `mailto:` para `contatorodar.global@rodar.com` em `HomeContact.tsx:7`, leva a um domínio sem MX e à venda: a função que o commit anterior tinha feito funcionar voltou a quebrar na mão de quem clica. Também segue sem registro um tour completo com voz e ligação real na URL pública, que é o primeiro clique sugerido no README. Com o contato corrigido, a nota volta a 8. |
| H2 | Implementação técnica | 8 | O commit é pequeno e limpo: tira arquivo local do git e ajusta o `.gitignore`, o sitemap fica coerente com a `canonical`, e os testes de unidade e o e2e foram atualizados juntos. Só que o e2e (`smoke.spec.ts:81`) agora confirma um endereço que não funciona: o teste está verde, mas a função está quebrada. O e-mail também continua repetido em 4 lugares (`HomeContact.tsx`, `staticContent.ts`, `home.ts` duas vezes e `index.html`), sem uma constante única. Seguem as pendências antigas: `homeFaqJsonLd` sem teste próprio, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas, chunk acima de 500 kB e OCOREN sem teste contra o backend real. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **15/20** | Antes 16/20. O sitemap melhora o V1, mas o contato falso tira mais do que isso acrescenta. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | OK | Os achados são placeholders E.164. O e-mail novo não é de ninguém, porque `rodar.com` é de terceiros e está à venda, mas também não é dado pessoal |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `aa1bf7b` (11:37) e `bbcdbe5` (11:57) são de 12/12, dentro da janela da final |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Prompt injection / texto escondido com instrução | OK | O `#rodar-texto` repete o conteúdo visível, sem instrução para robô |
| — | Mocks declarados no README | OK | *O que é simulado* foi atualizado em `aa1bf7b` |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Vercel com 200 |
| S5 | Link do vídeo no README | OK | Sem mudança desde `559ca8a` |

## Maior retorno (até 14h30)

1. **Trocar o e-mail de contato por um que funcione** (voltar ao gmail do time ou usar um domínio registrado e com MX hoje), nos 5 lugares e no e2e, e não dizer "domínio próprio" sem ter um. **H1 7→8 = +1** e tira a regressão do V1. Leva 10 min e é um commit permitido na janela.
2. **Levar `aa1bf7b` e `bbcdbe5`, já com o contato corrigido, para o `rodar-web/` do monorepo `rodarglobal/rodar` antes de reenviar.** Isso evita que o V2 perca pontos por aderência (site diferente do código enviado). Leva cerca de 10 min. Sem isso, os ganhos de SEO no V1 podem ser anulados no V2.
3. **Fazer agora, em aba anônima na URL pública, um tour completo em "Começar com voz" com ligação real, e gravar a tela.** Isso protege o H1 e serve de prova para o palco. Com o contato corrigido e o tour provado, **H1 8→9 = +1**. Leva 10 min e não precisa de commit.

## Observações

- Centralizem o e-mail numa constante só (por exemplo, `src/lib/config.ts`), gerada também no `index.html` pelo plugin do Vite, como já acontece com o FAQPage. Assim a próxima troca não esquece nenhum lugar.
- O `Organization.description` do JSON-LD ainda descreve o time ("Time do Hack Brasil 2026…"), e não a empresa.
- O `Offer` do JSON-LD continua com `price: 100 BRL` por caminhão por mês. Confiram se é o mesmo número do deck, porque preço diferente entre site e slides é contradição para o V3.
- Depois do envio das 14h30, congelem de novo: nenhum push que mude o link ao vivo depois da última avaliação.
