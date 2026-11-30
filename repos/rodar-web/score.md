# Judge: rodar-web, 2026-11-29 22:46

Gatilho: push na main de rodar-web 033c898 por HenryFacens. Commit avaliado: 033c898.

**Nota do repo: 16 / 20** (H1+H2)

Desde o score de `8f687f7` (15/20, 29/11 00:24) entraram dois merges, `3c494bb` e `033c898`, e com eles 5 commits de produto (`9622db1`, `8f74d71`, `e1a39f7`, `b73fb91`, `ae94839`). São 21 arquivos, +338/−34:

- `9622db1` / `8f74d71`: a etapa do tour só avança quando o AvisAI termina de falar. O campo de celular mostra `+55` fixo e aplica máscara (`formatMobileInput`). Depois da ligação, o tour repete o que o recebedor disse e o que ficou registrado (`receiverCallRecap`, chaves `callHeard`, `callRegistered`, `callNoAnswer`).
- `e1a39f7`: **corrige um bug que estava em produção.** Quando `VITE_API_BASE_URL` termina em `/` (caso da Vercel), a página abria `//cco/stream`, recebia 404 e o tour ficava parado até o teto de 210 s depois de o agente desligar. Agora a URL sai de `demoStreamUrl()`, que tem teste.
- `b73fb91`: quando `POST /demo/ligar` devolve 503, ou quando não há backend, o cartão "Receba a ligação do agente" some até a página ser recarregada (`realCallAvailable` + `useSyncExternalStore`). O README, `INTEGRACAO-BACKEND.md` e `DESIGN.md` passam a falar em LiveKit em vez de Agora RTC, e a linha 313 ("O que é simulado") explica que a ligação real é uma opção do modo com backend. **Fecha o alerta de contradição no README que vinha de dois scores.**
- `ae94839`: cache negativo da Routes API (`FleetMap.tsx:123-128`) e três testes de contrato de `/cco/estado`. **Fecha dois alertas de H2 que vinham de quatro scores seguidos.**

Rodei localmente em `033c898`, depois de `npm ci`. `typecheck` não deu erros. `lint` passou sem avisos. `npm test` passou **171/171** (eram 163). `build` passou, com o aviso de chunk acima de 500 kB de sempre. Não rodei o e2e (o runner não tem Chromium). Em `rodar-web-beta.vercel.app`, `/`, `/home`, `/demo` e `/dashboard/mobile-demo` respondem 200. O bundle publicado já contém `demoStreamUrl` (`replace(/\/+$/,"")}/cco/stream`), o tratamento do 503 e o `+55` fixo (`rc-real-country`), ou seja, o deploy corresponde a este commit.

`sh scripts/check-rules.sh ../rodar-web` deu **0 FALHA e 2 RISCOS**: S5 (o README não tem o link do vídeo de até 3 min) e X6 (possíveis CPF e telefone, que são placeholders). X1, X3, X4 e X7/X8 estão OK. Faltam 1d1h para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo), com cerca de 25h de prazo:** `README.md:39` ainda é `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O `tour.mp4` de 1 min 9 s (linhas 23 e 33) não substitui o vídeo da submissão. É o único entregável pendente neste repo e conta para o projeto inteiro (S5/X7).
- **A correção do stream (`e1a39f7`) não foi conferida com uma ligação real na URL pública.** O bug que ela corrige travava o tour em produção. O código publicado está certo, mas ninguém registrou um tour completo com ligação real em `rodar-web-beta.vercel.app` depois do deploy. O próprio `STATUS.md` diz que o resumo falado depois da ligação "não foi reconferido com ligação real". Se o vídeo mostrar esse trecho, esse é o primeiro teste a fazer.
- **Push às 22:46 de 29/11, com três commits de mesmo horário.** Cada push a partir daqui é risco para o que o vídeo vai mostrar. Grave sobre este commit (CI verde) e congele `/home`, `/demo` e `MobileWebDemoPage`.
- **X6 (registro):** `docs/RODAR-telas/.../04-trip-dispatch-cadastro/index.html:79` (CPF zerado) e `src/assets/locales/dispatch.ts:62,216,292,446` (`+5511999999999` em texto de validação) são placeholders: **OK**. A ligação real só usa o número do próprio visitante, com aceite, e o grava mascarado.
- **STATUS desatualizado:** o `STATUS.md` do time para em `3c494bb`. Faltam `e1a39f7` (barra dupla no stream), `b73fb91` (cartão some no 503, README com LiveKit) e `ae94839` (cache negativo, contrato `/cco/estado`). A linha 75 ainda fala em "146 testes", e hoje são 171. A linha 35 diz que o build foi "não reconferido". O README (linha 35) diz "156 no web", e hoje são 171. Nada marcado **Ok** falta no código. Cabe ao time rodar `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | A demo pública está no ar e corresponde ao commit. "Ver a demo" entra sem login. O ciclo tirou duas formas de a demo quebrar na mão do júri: o tour que travava 210 s depois da ligação em produção (barra dupla no `/cco/stream`) e o cartão de ligação que aparecia sem trunk configurado (agora some no 503). Typecheck, lint, 171 testes e build passam. Não sobe a 9 porque a rubrica pede "várias execuções, nada quebra", e o tour com ligação real na URL pública não foi conferido depois da correção. O resumo falado também não foi reconferido. Falta ainda o vídeo de 3 min, que é a prova que o júri vê sem executar nada. |
| H2 | Implementação técnica | 8 | Fecharam três dos quatro alertas de H2 que se repetiam: contrato de `/cco/estado` testado, inclusive com rejeição de motivo, modo ou status fora do contrato; cache negativo da Routes API; e README coerente sobre LiveKit e SIP. A disponibilidade da ligação usa um store externo pequeno com `useSyncExternalStore`, e a URL do stream virou função pura com teste. As integrações não triviais estão bem usadas: LiveKit, SIP pelo backend, SSE e Google Routes. Não chega a 9 porque `MobileWebDemoPage.tsx` tem 1.230 linhas, não há teste do 503 que esconde o cartão nem do cache negativo, e a contagem de testes do README está defasada. |
| H3 | Impacto | avaliado no projeto | Sem nota. A ligação real em que o AvisAI repete o que o recebedor disse (doca, previsão) mostra o fluxo de informação motorista → recebedor → registro, que é o centro da trilha. |
| H4 | Comunicação | avaliado no projeto | Sem nota. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **16/20** | Subiu de 15. H2 7→8, por fechar os alertas antigos de contrato, cache e README. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK | O README (linha 382) declara a origem no UNMUTE by Agora, de 21 e 22/11, nos mesmos repos |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork (check-rules) |
| X6 | Sem dado pessoal real | OK | Placeholders. A ligação real usa o número do visitante, com aceite, e o grava mascarado |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | A seção "O que é simulado" (linha 313) agora separa a Demo local da ligação real com backend |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e o trunk SIP do backend. Não há mais menção a Agora RTC |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home` e `/demo`, no ar e no commit atual |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente (linha 39) |

## Maior retorno

1. **Gravar o vídeo de até 3 min sobre `033c898` e pôr o link na linha 39 do README.** Abra com a frase da home ("Seu caminhão ficou 11h40 na doca..."), mostre um segundo da seção Fontes, entre em `/demo` e faça o tour com voz. Mostre a ligação real tocando no celular e o AvisAI repetindo a doca que o "recebedor" disse. Feche com a estadia calculada. Isso fecha o RISCO S5. **H1 8→9 = +1**, e é o item que mais pesa no H4 do projeto.
2. **Antes de gravar, fazer 3 tours completos com ligação real na URL pública e registrar o resultado no `STATUS.md`** (via `/registrar`). É o teste que falta para provar que `e1a39f7` resolveu o travamento em produção e que o resumo falado funciona. **Evita H1 8→7 (−1)** se o tour travar diante do júri. Também sustenta o 9 do item 1.
3. **Teste do 503 (`realCallAvailable` falso depois de `requestRealCall` com 503) e do cache negativo, e a contagem de testes do README atualizada para 171.** São mudanças pequenas e sem risco para a demo. **H2 8→8,5**, ou seja, protege a nota mais do que a sobe. Se houver qualquer dúvida de estabilidade, não faça: o item 1 vale mais.

## Observações

- O cache negativo grava `base` sob `trip.id`. Se o backend mudar os `routePoints` da mesma viagem, o mapa continua com o traçado antigo até os recursos do mapa serem recriados. O comentário no código diz isso. É aceitável para a demo e só afeta o modo API.
- O ciclo foi o certo: menos funcionalidade nova, mais "não quebra na mão do júri". A partir daqui, a melhor coisa que este repo pode fazer pela nota é não mudar mais.
- Os merges usam merge commit (sem squash), o que está certo. O assunto `merge: ...` não segue o formato convencional, mas isso não afeta a nota.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8).
