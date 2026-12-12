# Judge: rodar-web, 2026-12-12 12:23

Gatilho: push na main de rodar-web 5713b0f por HenryFacens. Commit avaliado: 5713b0f.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`bbcdbe5`, 15/20, 11:57) entrou um commit, `5713b0f` (12/12, 12:23 BRT, dentro da janela da final). São 5 arquivos (+6/−6), e ele faz exatamente o que o score anterior pediu no item 1:

- O contato volta de `contatorodar.global@rodar.com` (domínio sem MX e à venda) para `h3nry.almeida@gmail.com`, que recebe mensagens. A troca aparece em `HomeContact.tsx:7`, `staticContent.ts:15`, `home.ts:275,613`, no `contactPoint` do JSON-LD (`index.html:26`) e no e2e (`tests-e2e/smoke.spec.ts:81`).
- A mensagem do commit explica o porquê ("o rodar.com não tem MX e está à venda").
- Não sobrou nenhuma menção a `rodar.com` nem a "domínio próprio" em `src/`, `public/`, `index.html`, `README.md` ou `tests-e2e/`.

**Conferido agora (12:23):**

- `npm ci` ok, `npm test` **186/186**, `npm run lint` limpo (183 arquivos) e `npm run build` ok. Continua o aviso de chunk acima de 500 kB.
- A produção (Vercel) já roda o `5713b0f`:

  | Rota | Status | TTFB | Tamanho | O que confere |
  |---|---|---|---|---|
  | `/home` | 200 | 300 ms | 21 kB | gmail aparece 2 vezes no HTML, `rodar.com` nenhuma |
  | `/sitemap.xml` | 200 | 286 ms | 319 B | |
  | `/robots.txt` | 200 | 321 ms | 79 B | |
  | `/llms.txt` | 200 | 288 ms | 14 kB | gmail aparece 1 vez |

- Nada de `.idea`, `.DS_Store`, `node_modules` ou `.env` no git.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11.
- S4/S5: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros declarados. Sem `.env` e com a main em dia.
- X6: o RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e de `src/assets/locales/dispatch.ts:62,216,292,446`. São o placeholder E.164 `+5511999999999`, portanto fictício: OK.

## Alertas

- **Resolvido: a regressão do contato.** O `mailto:` volta a um endereço que recebe e-mail, e o site não afirma mais ter um domínio próprio que não existe. A ressalva para o V1 continua: é um gmail pessoal, não um contato com cara comercial, e o site segue em `rodar-web-beta.vercel.app` (subdomínio de prévia). Isso não é regressão, é o estado de `aa1bf7b`.
- **Precisa de humano (V2, aderência): o `5713b0f` tem de chegar ao `rodar-web/` do monorepo `rodarglobal/rodar` antes de gastar um crédito.** O `STATUS.md` diz que o `bbcdbe5` foi sincronizado em `6e3f0a8`. Se o monorepo parar aí, o Devin vê o gmail no site e o `rodar.com` no código, uma divergência pequena, mas que conta como aderência. Não li o monorepo, porque o modo repositório não abre os outros repos.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` ainda registra o `bbcdbe5` como "contato oficial em domínio próprio" e diz "nenhum gmail no HTML". As duas coisas são falsas desde o `5713b0f`. As linhas 83 e 87 ainda dizem "171 testes" (são 186). Quem corrige é o time, com `/registrar rodar-web`, e deve registrar que `rodar.com` não é do time.
- **No HTML sem JavaScript, o H1 continua dentro de um bloco escondido visualmente** (`clip-path:inset(50%)` em `#rodar-texto`). É fallback com o mesmo conteúdo da página e **não é prompt injection**. Já existia antes, então não é regressão.
- **Pontos fortes conferidos, nenhuma regressão.** Continuam no ar:
  - a proposta de valor no `title`, no H1 e na primeira dobra;
  - as fontes (`HOME_SOURCES`);
  - a transparência (README *O que é simulado* e "Dados de demonstração fictícios");
  - o `/llms.txt` (200, Markdown) e o fallback em texto;
  - o HTTP 200 rápido.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Volta a 8, como o score anterior previa com o contato corrigido. O site está no ar com o `5713b0f`, os 4 endereços conferidos respondem 200 em cerca de 300 ms, e o único canal comercial (`HomeContact.tsx:7`) leva a uma caixa que recebe mensagens. Não chega a 9 porque ainda não há registro de um tour completo com voz e ligação real na URL pública, que é o primeiro clique sugerido no README. |
| H2 | Implementação técnica | 8 | O commit é cirúrgico: 6 linhas, e o e2e (`smoke.spec.ts:81`) foi atualizado junto e agora confirma um endereço que funciona. O e-mail continua repetido em 5 lugares (`HomeContact.tsx`, `staticContent.ts`, `home.ts` duas vezes e `index.html`), sem uma constante única. Foi esse espalhamento que permitiu a troca errada de 11:57. Seguem as pendências antigas: `homeFaqJsonLd` sem teste próprio, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas, chunk acima de 500 kB e OCOREN sem teste contra o backend real. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **16/20** | Antes 15/20. Volta ao nível de `aa1bf7b`, agora com o sitemap coerente. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | OK | Os achados são placeholders E.164. O gmail é de um integrante do time e foi publicado por ele, não é dado de terceiro |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `aa1bf7b`, `bbcdbe5` e `5713b0f` são de 12/12, depois das 11h30 |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Prompt injection / texto escondido com instrução | OK | O `#rodar-texto` repete o conteúdo visível, sem instrução para robô |
| — | Mocks declarados no README | OK | Seção *O que é simulado* |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Vercel com 200 |
| S5 | Link do vídeo no README | OK | Sem mudança desde `559ca8a` |

## Maior retorno (até 14h30)

1. **Levar o `5713b0f` ao `rodar-web/` do monorepo `rodarglobal/rodar` e conferir que ele é igual ao link ao vivo antes de reenviar.** Protege o V2, que hoje está em 9,00, contra perda de ponto por aderência. Ganho no repo: 0, mas evita uns −0,5 no V2 (cerca de −0,17 na geral). Leva cerca de 5 min.
2. **Fazer agora, em aba anônima na URL pública, um tour completo em "Começar com voz" com ligação real, e gravar a tela.** Prova que o produto funciona na mão do júri e serve de material para o palco. **H1 8→9 = +1.** Leva 10 min e não precisa de commit.
3. **Centralizar o e-mail numa constante única** (por exemplo, em `src/lib/config.ts`), injetada também no `index.html` pelo plugin do Vite, como já acontece com o FAQPage, e cobrir o JSON-LD com um teste. **H2 8→8,5**, e a próxima troca não esquece nenhum lugar. Leva 15 min. Só vale fazer se der tempo depois dos itens 1 e 2: cada push muda o link ao vivo.

## Observações

- Domínio próprio: para tirar o "subdomínio de prévia" do V1, é preciso registrar um domínio de fato e configurar o MX e a Vercel. Em menos de 2h isso é arriscado, por causa da propagação de DNS e do certificado. Melhor deixar para depois da final do que repetir o caso do `rodar.com`.
- O `Organization.description` do JSON-LD ainda descreve o time ("Time do Hack Brasil 2026…"), e não a empresa.
- O `Offer` do JSON-LD continua com `price: 100 BRL` por caminhão por mês. Confiram se é o mesmo número do deck, porque preço diferente entre site e slides é contradição para o V3.
- Depois do envio das 14h30, congelem de novo: nenhum push que mude o link ao vivo depois da última avaliação.
