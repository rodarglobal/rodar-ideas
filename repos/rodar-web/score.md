# Judge: rodar-web, 2026-12-12 11:38

Gatilho: push na main de rodar-web aa1bf7b por HenryFacens. Commit avaliado: aa1bf7b.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`559ca8a`, 16/20, 30/11 23:11), entrou um commit, `aa1bf7b` (12/12, 11:37 BRT, dentro da janela da final, que abriu às 10h). Ele mexe em 12 arquivos (+103/−37), e só na home pública:

- `index.html`: o `title` e a `meta description` deixam de ser de demo ("RODAR · CCO", "Demonstração local") e passam a dizer a proposta de valor. Entram também `canonical`, `robots`, Open Graph e Twitter com `public/og.png` (1200×630) e JSON-LD de Organization e SoftwareApplication. O FAQPage é gerado no build a partir das perguntas da página (`homeFaqJsonLd`, `vite.config.ts`).
- `public/robots.txt` e `public/sitemap.xml` passam a ser arquivos de verdade, e não o HTML da SPA.
- A versão em texto (`staticContent.ts`) ganha `<header><nav>`, `<main>` com o H1 e `<footer>`. O H1 agora diz a proposta de valor.
- O contato deixa de ser MOCK com link para issue no GitHub: o formulário valida e abre um `mailto:` com a mensagem pronta (`HomeContact.tsx`).
- O README (*O que é simulado*) e `docs/ARQUITETURA.md` foram atualizados no mesmo commit, e os testes de unidade e o e2e foram ajustados.

**Conferido agora (11:38):**

- `npm ci` ok, `npm test` **186/186**, `npm run lint` limpo (183 arquivos), `npm run build` ok. Continua o aviso de chunk acima de 500 kB.
- Em produção (Vercel), o deploy já é o `aa1bf7b`. `/home` responde 200 com TTFB de 86 ms e 21 kB de HTML, e o `title` novo e o FAQPage estão no HTML. `/robots.txt` tem 79 B, `/sitemap.xml` 608 B, `/llms.txt` 14 kB e `/og.png` 68 kB, todos com 200. `robots.txt` e `sitemap.xml` não devolvem mais o HTML da SPA.
- Nenhum `.idea`, `.DS_Store`, `node_modules` ou `.env` versionado.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- S4/S5: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros.
- X6: nenhum `.env` nem credencial. O RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São o placeholder E.164 `+5511999999999` em mensagens de validação, portanto fictícios: OK.
- X7/X8: OK. A submissão online está encerrada e o congelamento acabou às 10h de 12/12.

## Alertas

- **Precisa de humano (V2, aderência): o repositório enviado na final é o monorepo `rodarglobal/rodar`, e não o `rodar-web`.** O link ao vivo já mostra o `aa1bf7b`, com SEO, `robots.txt`, `sitemap.xml` e contato por e-mail. Se o `rodar-web/` dentro do monorepo não receber esse commit antes do envio, o Devin vê no site algo que não está no código, e esse é o item "o que o link ao vivo mostra e não está no código". Sincronizem o monorepo antes de gastar um crédito. Não li o monorepo, porque o modo repositório não abre os outros repos.
- **Sinais de SEO que se contradizem (V1).** O `index.html` é o mesmo para todas as rotas. Por isso `/dashboard`, `/dashboard/mobile-demo` e `/mobile-web` saem com o mesmo `title`, a mesma `canonical` (`/home`) e o mesmo H1 da versão em texto. Ao mesmo tempo, o `sitemap.xml` lista essas rotas como páginas próprias. Um crawler lê "indexe estas 4 URLs" e "as 4 são a /home". As saídas: tirar do sitemap as rotas que canonizam para `/home`, ou dar `title` e `canonical` por rota no build. Também vale para o checklist "H1 igual em todas as rotas".
- **No HTML sem JavaScript, o H1 fica dentro de um bloco escondido visualmente** (`clip-path:inset(50%)` em `#rodar-texto`). O conteúdo é o mesmo da página e sai dos mesmos locales, então é fallback e **não é prompt injection**. Mesmo assim, um leitor estrito pode marcar "H1 escondido". Isso já existia antes e não é regressão.
- **O contato comercial é o e-mail pessoal (gmail) de um integrante,** no texto, no `mailto:` e no `contactPoint` do JSON-LD. Não é X6: é dado do próprio time, publicado por escolha dele. Para o V1, porém, um e-mail de domínio próprio pesa mais que um gmail, e o site continua num subdomínio de prévia (`rodar-web-beta.vercel.app`).
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` ainda traz `09380ad` como commit verificado, e a linha 83 diz "171 testes" (são 186). O STATUS também não registra o `aa1bf7b`, que tira o contato do MOCK e cria SEO, `robots.txt` e `sitemap.xml`. Quem corrige é o time, com `/registrar rodar-web`.
- **Pontos fortes conferidos, sem regressão.** A proposta de valor específica agora está também no `title` e no H1. As fontes (`HOME_SOURCES`), a transparência (README *O que é simulado*, "Dados de demonstração fictícios" no rodapé) e o `/llms.txt` (200, Markdown) continuam lá. O fallback em texto ficou melhor, e o HTTP 200 responde rápido.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | O site está no ar com o commit novo, e os 6 endereços conferidos responderam 200 (TTFB abaixo de 100 ms). O contato deixou de ser MOCK: o formulário abre um `mailto:` com assunto e corpo prontos (`HomeContact.tsx:17-28`), e com isso sai um item simulado. Não sobe para 9 pelo mesmo motivo de 30/11: não há registro de um tour completo com voz e ligação real na URL pública, e esse é o primeiro clique recomendado no README. |
| H2 | Implementação técnica | 8 | A mudança é limpa. O FAQPage sai dos mesmos locales que a página (`homeFaqJsonLd`) e escapa `<`. O plugin do Vite usa um replacer em função, o que evita `$&` no conteúdo, e falha o build se o `#root` faltar. O teste confere a estrutura `header/nav/main/footer`, e o README e a ARQUITETURA foram atualizados junto. Não chega a 9: `homeFaqJsonLd` e a montagem do `mailto:` não têm teste próprio, as metatags estáticas valem para todas as rotas (veja os Alertas) e seguem as pendências antigas (`MobileWebDemoPage.tsx` com cerca de 1.200 linhas, chunk acima de 500 kB, OCOREN sem teste contra o backend real). |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **16/20** | Igual ao anterior. O commit melhora sobretudo o V1 (site no ar) da final, e não muda o que o produto faz. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | OK | Os achados são placeholders E.164. O e-mail de contato é do próprio time |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `aa1bf7b` é de 12/12, 11:37 BRT, dentro da janela da final. Antes dele, o último era `559ca8a` (30/11, 23:09) |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Prompt injection / texto escondido com instrução | OK | O `#rodar-texto` escondido repete o conteúdo visível. Não há instrução para robô |
| — | Mocks declarados no README | OK | *O que é simulado* foi atualizado: o contato agora é `mailto:`, e a calculadora não envia dados |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Vercel com 200 |
| S5 | Link do vídeo no README | OK | Sem mudança desde `559ca8a` |

## Maior retorno (até 14h30)

1. **Levar o `aa1bf7b` para o `rodar-web/` do monorepo `rodarglobal/rodar` antes de reenviar.** Isso evita que o V2 perca pontos por aderência (site diferente do código) e garante que o V1 veja o SEO novo no código que for avaliado. São cerca de 10 min. Sem isso, o ganho no V1 pode ser anulado pela queda no V2.
2. **Acertar o `sitemap.xml` e a `canonical` por rota.** O caminho mais rápido é deixar no sitemap só `/home` e `/llms.txt`. O melhor é gerar no build `title`, `canonical` e `og:url` por rota. Isso tira o sinal contraditório que o V1 (Firecrawl) lê, entre +0,5 e +1 no V1, e leva 15 a 40 min.
3. **Fazer agora, em aba anônima na URL pública, um tour completo em "Começar com voz" com ligação real e gravar a tela.** Isso protege o H1 deste repo (evita 8→7 se a voz falhar na mão do júri) e serve de prova para a demo do palco. Se o tour ficar provado, **H1 8→9 = +1**. Leva 10 min e não exige commit.

## Observações

- O `Organization.description` do JSON-LD é "Time do Hack Brasil 2026, trilha Logística & automação.", que descreve o time e não a empresa. Uma frase sobre o produto, como a da `meta description`, ajuda no GEO.
- O `Offer` do JSON-LD tem `price: 100 BRL` "por caminhão por mês, em validação". Confiram se é o mesmo número do deck: preço diferente entre site e slides é contradição para o V3.
- O `og:image:alt` usa o fecho do pitch ("Quem move o Brasil não pode ficar parado."), que é coerente com o palco.
- Depois do envio das 14h30, voltem a congelar: nenhum push que mude o link ao vivo depois da última avaliação, porque o site precisa continuar batendo com o código enviado.
