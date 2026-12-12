# Judge: rodar-web, 2026-12-12 13:11

Gatilho: push na main de rodar-web 30ef756 por HenryFacens. Commit avaliado: 30ef756.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`5713b0f`, 16/20, 12:23) entraram dois commits, ambos de 12/12 e dentro da janela da final:

- **`b3a313f`** (3 arquivos, +22/−22) troca "o AI" por "o agente" em toda a home. O link do código-fonte no fallback passa a apontar o monorepo, e a seção de contato ganha uma nota honesta: o e-mail é o do Henry, e o domínio próprio fica para o primeiro piloto (`home.ts`, `introAfter`).
- **`30ef756`** (10 arquivos, +255/−38) traz quatro mudanças:
  - **Prova social de campo ampliada.** Entra `HOME_FIELD_VOICES` (`model.ts`), com a indústria, os motoristas e o SETCESP, renderizado em `HomeSections.tsx:138-144` e no fallback (`staticContent.ts:96-100`). O registro está em `evidence/validacao-campo.md` (7 linhas novas). Todas as vozes estão sem nome e rotuladas como "validação do problema, não uso do produto".
  - **Fallback visível.** O `#rodar-texto` deixa de usar o recorte de 1 px (`clip-path:inset(50%)`) e passa a ter estilo legível (`STATIC_STYLE`). O H1 do HTML sem JavaScript agora é o mesmo do `HomeHero` ("Seu caminhão ficou 11h40 na doca. Agora isso tem registro."). Isso resolve o alerta antigo de bloco escondido com texto e o de H1 diferente entre as duas leituras.
  - **HTML próprio por tela.** O plugin `routeTextVersions` (`vite.config.ts:63-83`) gera `dist/rotas/{dashboard,mobile-demo,mobile-web,login}.html`, cada um com `title`, `description`, `canonical`, OG/Twitter, `noindex` e o H1 da tela. O `vercel.json` aponta cada rota para o seu arquivo, e o build quebra se alguma meta sumir do `index.html` (`routeHtml`, linha 330).
  - **`robots.txt` com 12 robôs pelo nome**, incluindo GPTBot, ClaudeBot, PerplexityBot, Google-Extended e FirecrawlAgent, além do `Sitemap`.

**Conferido agora (13:11):**

- `npm ci` ok, `npm test` **188/188** (2 testes novos em `tests/home.test.mjs`: HTML por tela contra o H1 renderizado e o `vercel.json`, e os robôs no `robots.txt`), `npm run lint` limpo (183 arquivos) e `npm run build` ok. Continua o aviso de chunk acima de 500 kB (`GLTFLoader` 653 kB, `livekit-client` 532 kB).
- Os H1 de `dist/rotas/*.html` batem com o código: `monitoring.title` (`DashboardPage.tsx:71`), `mobileDemo`/`mobileWeb.title` e `auth.title` (`LoginPage.tsx:52`, "Cada hora parada tem uma história.").
- A produção (Vercel) já serve o `30ef756`, com os tamanhos idênticos aos do build local:

  | Rota | Status | TTFB | Tamanho | Title |
  |---|---|---|---|---|
  | `/home` | 200 | 135 ms | 23,3 kB | RODAR · Agente de voz que avisa a doca e registra a espera do caminhão |
  | `/dashboard` | 200 | 100 ms | 3,9 kB | RODAR · Monitoramento da operação |
  | `/dashboard/mobile-demo` | 200 | 94 ms | 3,9 kB | RODAR · Demo do app mobile |
  | `/mobile-web` | 200 | 104 ms | 3,8 kB | RODAR · O app RODAR, no navegador. |
  | `/login` | 200 | 102 ms | 3,9 kB | RODAR · Cada hora parada tem uma história. |
  | `/robots.txt` | 200 | 82 ms | 491 B | 13 `User-agent` |
  | `/llms.txt` | 200 | 83 ms | 16,1 kB | |
  | `/sitemap.xml` | 200 | 72 ms | 319 B | |

- Nada de `.idea`, `.DS_Store`, `node_modules` ou `.env` no git.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- README: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros. Sem `.env` e sem credencial. Main em dia, e o congelamento terminou.
- X6: o RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e de `src/assets/locales/dispatch.ts:62,216,292,446`. São o placeholder E.164 `+5511999999999`, portanto fictício: OK.

## Alertas

- **Precisa de humano (V2, aderência): levar `b3a313f` e `30ef756` ao `rodar-web/` do monorepo `rodarglobal/rodar` antes de gastar um crédito.** Este é o commit com mais superfície visível ao jurado desde a tentativa 1: a seção *Em campo* nova, o fallback visível, os `rotas/*.html`, o `robots.txt` e o `vercel.json`. Se o monorepo enviado ficar em `9f6d557`, o Devin vê no link ao vivo um conteúdo que não está no código, e é exatamente isso que o V2 desconta. O modo repositório não abre o monorepo, então não conferi daqui.
- **Risco novo, pequeno (UX): o fallback agora é visível e pode piscar.** Com JavaScript ligado, o texto puro (`STATIC_STYLE`) aparece até o React montar e trocar o `#root`. Com o TTFB de cerca de 100 ms quase não se nota, mas em 4G lento pode aparecer um "flash" de página sem estilo antes da landing. Não é regressão de ponto forte: o fallback, o `llms.txt` e o HTTP 200 continuam lá. Vale olhar uma vez no celular com a rede limitada.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20) e registra "186/186 unit". Faltam `b3a313f`, `30ef756` e os 188 testes. O README já diz 188 e 843 no total. Quem corrige é o time, com `/registrar rodar-web`.
- **Resolvidos neste commit:**
  - o bloco escondido com texto (`#rodar-texto` com `clip-path`);
  - o H1 do HTML sem JavaScript diferente do renderizado;
  - o H1 e o title iguais em todas as rotas;
  - o `robots.txt` só com `User-agent: *`.

  Nenhum deles era prompt injection. O fallback sempre repetiu o conteúdo visível, e agora nem escondido está.
- **Pontos fortes conferidos, nenhuma regressão:**
  - proposta de valor no `title`, no H1 e na primeira dobra;
  - fontes (`HOME_SOURCES`);
  - transparência: README *O que é simulado*, "sem piloto" e "não é endosso" em `validacao-campo.md`;
  - `/llms.txt` (200, Markdown, 16 kB);
  - HTTP 200 rápido;
  - testes e CI (lint, typecheck, unit, build e e2e).

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | O site está no ar com o `30ef756`, e as 8 rotas conferidas respondem 200 em cerca de 100 ms, cada tela com o seu título e H1. Pelo que se vê sem rodar o JavaScript, nada quebrou: os HTML por tela carregam o mesmo bundle (`type="module"` presente nos 5 arquivos). Não chega a 9 porque ainda não há registro de um tour completo com voz e ligação real na URL pública, que é o primeiro clique sugerido no README. |
| H2 | Implementação técnica | 8 | O gerador de HTML por tela é bem feito: sai das mesmas fontes de texto (`staticContent.ts`), falha o build se uma meta sumir e tem teste que compara o H1 com a tela e com o `vercel.json`. As fraquezas continuam: o e-mail fica repetido (`TEAM_CONTACT_EMAIL` em `HomeContact.tsx:7` e `staticContent.ts:14`, mais `home.ts:292,649` e `index.html:26`), o `SITE` está duplicado (`vite.config.ts:312` e `staticContent.ts` `SITE_URL`) e os títulos das rotas estão escritos à mão em `staticRoutePages` em vez de lidos dos locales. O teste cobre isso, mas é uma segunda fonte. Seguem as pendências antigas: `MobileWebDemoPage.tsx` com cerca de 1.200 linhas, chunks acima de 500 kB e OCOREN sem teste contra o backend real. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **16/20** | Igual ao anterior. O ganho deste commit é quase todo no jurado do site (V1), que não é critério de repo. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | OK | Os achados são placeholders E.164. As vozes de campo novas não têm nome de pessoa nem de empresa (`validacao-campo.md`, seção *Privacidade*). O gmail é de um integrante do time |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `b3a313f` (12:26 BRT) e `30ef756` (13:11 BRT) estão dentro da janela da final |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Prompt injection / texto escondido com instrução | OK | O `#rodar-texto` agora é visível e repete o conteúdo da página, sem instrução para robô. O `robots.txt` só tem `Allow` |
| — | Mocks declarados no README | OK | Seção *O que é simulado*, atualizada com `HOME_FIELD_VOICES`, o `robots.txt` e o `vercel.json` |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Vercel com 200 |
| S5 | Link do vídeo no README | OK | YouTube, sem mudança desde `559ca8a` |

## Maior retorno (até 14h30)

1. **Sincronizar `b3a313f` e `30ef756` no `rodar-web/` do monorepo `rodarglobal/rodar` e conferir que o diff entre os dois é vazio antes de reenviar.** Protege o V2 (9,00 na tentativa 1) contra perda por aderência: a seção *Em campo*, o fallback e os `rotas/*.html` estão no ar e precisam estar no código enviado. Ganho no repo: 0, mas evita cerca de −0,5 a −1 no V2 (−0,17 a −0,33 na geral). Leva cerca de 5 min.
2. **Fazer agora, em aba anônima na URL pública, um tour completo em "Começar com voz" com ligação real, gravando a tela.** Abra também `/home` com a rede em "Slow 4G" para ver se o flash do fallback incomoda. **H1 8→9 = +1.** Leva 10 min e não precisa de commit.
3. **Parar de mexer no link ao vivo depois do envio.** Se sobrar tempo antes dele, centralize `TEAM_CONTACT_EMAIL` e `SITE_URL` numa constante só (`src/lib/config.ts`, importada pelo `vite.config.ts`, como já acontece com `staticContent`) e faça `staticRoutePages` ler os títulos dos locales. **H2 8→8,5**, em 15 min, mas cada push muda o link ao vivo e obriga a repetir o item 1. Só vale se os itens 1 e 2 já estiverem feitos.

## Observações

- A prova social continua sem nome nem cargo, de propósito e por privacidade. Para o V1, que pede "cliente, piloto, depoimento com nome e cargo", ela sobe de "relatos de 2 recebedores" para "6 pessoas em 4 pontos da cadeia, mais SETCESP", mas não chega ao teto. Uma frase autorizada, com cargo e empresa, renderia mais do que mais linhas anônimas.
- A nota em `introAfter` ("o e-mail institucional é um custo que deixamos para o primeiro piloto") é transparente e coerente com o caso `rodar.com`. O V1 pode continuar lendo o contato como "não comercial", mas sem contradição.
- O `Offer` do JSON-LD segue com `price: 100 BRL` por caminhão por mês, "em validação". Confiram se é o mesmo número do deck: preço diferente entre site e slides é contradição para o V3.
- O `Organization.description` do JSON-LD ainda descreve o time ("Time do Hack Brasil 2026…"), e não a empresa.
- O sitemap segue com `/home` e `/llms.txt`. As telas da demo ficam em `noindex, follow`, o que é coerente.
