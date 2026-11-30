# Judge: rodar-web, 2026-11-30 20:52

Gatilho: push na main de rodar-web 248b065 por HenryFacens. Commit avaliado: 248b065.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`b06a1a6`, 16/20, 30/11 20:02), entrou um commit:

- `248b065`, só texto: a versão em texto da home (bloco escondido no HTML e `/llms.txt`) e dois comentários (`staticContent.ts`, `vite.config.ts`) trocam "robôs avaliadores" / "automated judges" por "ferramentas automáticas" / "other automated tools". São 4 linhas em 3 arquivos, sem efeito na página vista no navegador. A troca é boa, porque o texto antigo parecia escrito para agradar um avaliador automático. Para um jurado humano que abrisse o `/llms.txt`, isso pesava contra.

**Conferido agora (20:52):**

- `npm ci`, `npm test` **186/186**, `npm run lint` limpo (183 arquivos) e `npm run build` ok. O build só repete o aviso de chunk acima de 500 kB. Nenhum teste dependia da frase antiga.
- Em produção, `/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` responderam 200. O `/llms.txt` publicado já diz "ferramentas automáticas", então o deploy da Vercel está em dia com `248b065`.
- O `/health` do backend responde `ok` e `banco_ok`, com voz, Twilio, SIP e `demo_ligacao` configurados. O sha agora é `0ad28e5` (antes `c659e1a`) e aparece `auth_obrigatoria: true`. O painel manda `Authorization` em `src/services/api/client.ts`. Não refiz uma ligação real depois dessa mudança no backend.
- `README.md:47` continua apontando o vídeo `youtu.be/1K5iVs-vpV0`. Duração e conteúdo continuam sem conferência.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 2 RISCOS.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- S4/S5: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros.
- X6: nenhum `.env` nem credencial. O RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`, que são placeholders E.164 (`+5511999999999`) em mensagens de validação, ou seja, fictícios.
- X7/X8: a main está em dia. **RISCO de prazo:** faltam cerca de 3h07m.

## Alertas

- **Prazo (3h07m): este deveria ser o último push no rodar-web.** O deploy está verde e reflete a main. Qualquer commit a partir de agora só se justifica para evitar perda de S5 ou H1, nunca por texto ou SEO.
- **Precisa de humano (S5): falta confirmar que o vídeo tem no máximo 3:00 e mostra o produto funcionando.** O link abre sem login, mas a duração não foi lida. Abram em aba anônima antes das 23h59 e confirmem que é o mesmo link do formulário do Hack Brasil.
- **A voz continua sendo o primeiro clique recomendado, e o saldo não está confirmado.** `README.md:42` e o `/llms.txt` mandam o jurado para "Começar com voz". O `STATUS.md` registra os dois provedores sem crédito, sem registro de recarga, e o `/health` só prova configuração. Agora o backend também exige autenticação (`auth_obrigatoria: true`, sha novo `0ad28e5`), e ninguém refez o tour com voz na URL pública depois disso. Se falhar, o jurado vê `rodar.voz_indisponivel` logo na entrada: **H1 8→7**.
- **O vídeo só aparece em *Comece por aqui*.** A linha *Ver sem instalar nada* (`README.md:56`) ainda lista só os tours de 1 min, e um jurado pode tomá-los pelo vídeo da submissão.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` está com o commit verificado `09380ad`, e a linha do `d8041b4` ainda diz "**Falta:** o link do vídeo no YouTube". O link entrou em `b06a1a6` e o HEAD é `248b065`. Quem corrige é o time, com `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Os 5 endereços públicos deram 200 e o deploy reflete `248b065`. As telas não mudaram desde `5a27acd`: entrada sem login, R$ 525 no primeiro segundo, OCOREN com erros tratados e aviso quando falta voz. Não sobe para 9 porque não vi o vídeo, porque não há registro de tour completo com ligação real na URL pública e porque o saldo de voz, que é o primeiro clique recomendado, segue sem confirmação. Agora soma-se a autenticação nova no backend, ainda não reconferida pelo painel. |
| H2 | Implementação técnica | 8 | A mudança é só de texto e não afeta a qualidade. A CI roda lint, typecheck, 186 testes, build e e2e com Playwright. A versão em texto sai dos mesmos locales da página. LiveKit, SSE, Google Routes e EDI continuam bem usados. Não chega a 9: `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o OCOREN não tem teste contra o backend real, há chunk acima de 500 kB e `HomeField` não tem teste de componente. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O vídeo existe, mas conteúdo e duração precisam de humano. |
| | **Total do repo** | **16/20** | Igual ao anterior. A troca de frase tira um risco de percepção, mas não muda o que o produto faz. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21–22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados são placeholders E.164. O mascaramento do número do visitante é do backend e não foi verificado aqui |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | *O que é simulado* (`README.md:60`), login simulado e Keycloak como protótipo |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Os 5 links da Vercel deram 200, e o `/health` do backend está ok |
| S5 | Link do vídeo de até 3 min no README | OK no link; duração **precisa de humano** | `README.md:47` aponta `youtu.be/1K5iVs-vpV0`. Duração e conteúdo não foram conferidos |

## Maior retorno

1. **Fazer agora, na URL pública e em aba anônima, um tour completo em "Começar com voz", com ligação real.** O backend mudou (`0ad28e5`, `auth_obrigatoria`), e o saldo de voz não tem registro de recarga. Se falhar e não der para resolver até 23h59, troquem a recomendação de `README.md:42` (e do locale do `/llms.txt`) para **Só texto**, num único push. Isso **evita H1 8→7 (−1)**.
2. **Conferir o vídeo: no máximo 3:00, produto funcionando, mesmo link do formulário.** Se passar de 3 min, cortem e republiquem antes do prazo. Isso **evita perder S5/X7** e protege o H4 do projeto. **H1 8→9 = +1** só fica possível se o vídeo mostrar o tour completo funcionando.
3. **Se houver o push do item 1, aproveitem para pôr o link do YouTube em *Ver sem instalar nada* (`README.md:56`), como "vídeo da submissão, X min".** Não muda os pontos do repo, mas **evita −1 de percepção em H4 do projeto**. Sem o item 1, não façam esse push sozinho.

## Observações

- O título público do vídeo ("hackbrasil 2026 v3 legendado") pode ser trocado no YouTube sem commit, por exemplo para "RODAR: caminhão parado na doca, avisado antes".
- Já são três commits seguidos só de texto da versão escondida (`620ee7e`, `f469a41`, `248b065`). Isso não pesa na rubrica, porque o jurado humano vê a página renderizada. Parem aqui.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). Mantenham a Vercel, o backend e o vídeo no ar e acompanhem o saldo dos provedores de voz, o único ponto que pode quebrar sem commit.
