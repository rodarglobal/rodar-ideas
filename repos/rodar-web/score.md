# Judge: rodar-web, 2026-11-30 23:11

Gatilho: push na main de rodar-web 559ca8a por HenryFacens. Commit avaliado: 559ca8a.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`248b065`, 16/20, 30/11 20:52), entrou um commit:

- `559ca8a`, 1 linha do `README.md:47`: o vídeo de apresentação passa de `youtu.be/1K5iVs-vpV0` para `youtu.be/88lBMsY6Y_I`. Nenhum código mudou.

**Conferido agora (23:11):**

- `npm ci`, `npm test` **186/186** e `npm run lint` limpo (183 arquivos). Não refiz o build porque nenhum arquivo de código ou configuração mudou desde `248b065`, quando ele passou.
- Em produção, `/home`, `/dashboard`, `/dashboard/mobile-demo` e `/mobile-web` responderam 200. O `/health` do backend responde `ok` e `banco_ok`, com sha `0ad28e5`, `auth_obrigatoria: true` e voz, Twilio, SIP e `demo_ligacao` configurados (igual às 20:52).
- **Vídeo novo:** o oEmbed do YouTube responde 200 para `88lBMsY6Y_I`, então o vídeo não é privado (é público ou não listado). O título é o mesmo do anterior ("hackbrasil 2026 v3 legendado"), mas o upload é de outro canal (o anterior estava no canal de outro integrante). **A duração não foi lida:** o YouTube pediu "Sign in to confirm you're not a bot" ao IP da CI, o que é bloqueio anti-robô de datacenter e não prova que o vídeo exige login.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 2 RISCOS.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026 04:22.
- S4/S5: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros.
- X6: nenhum `.env` nem credencial. O RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`, que são placeholders E.164 (`+5511999999999`) em mensagens de validação, ou seja, fictícios.
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 0h48m.

## Alertas

- **Prazo (0h48m): este é o último push no rodar-web.** A partir das 00h00 de 01/12 qualquer commit é X8 e desclassifica. Até lá, só um push que salve S5, e nada mais.
- **Precisa de humano (S5/X7): o link do formulário do Hack Brasil tem de ser o `88lBMsY6Y_I`, e o vídeo tem de ter no máximo 3:00.** São dois uploads com o mesmo título em canais diferentes, o que facilita trocar um pelo outro sem perceber. Abram o link do painel do Hack Brasil em aba anônima, conectados a outra conta ou a nenhuma, e confirmem a duração e que ele abre sem login. Se o formulário estiver com o link antigo, o júri vê um vídeo e o README aponta outro.
- **A voz continua sendo o primeiro clique recomendado, e o saldo não está confirmado.** `README.md:42` e o `/llms.txt` mandam o jurado para "Começar com voz". O `STATUS.md` registra os dois provedores sem crédito e nenhuma recarga. Com `auth_obrigatoria: true` no backend, ninguém refez o tour com voz na URL pública. Se falhar, o jurado vê `rodar.voz_indisponivel` na entrada: **H1 8→7**.
- **O vídeo da submissão só aparece em *Comece por aqui*.** A linha *Ver sem instalar nada* (`README.md:56`) lista só os tours de 1 min, e um jurado pode achar que um deles é o vídeo da submissão. Depois do prazo isso não se corrige no repo. Na final, citem o link certo no slide.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` traz o commit verificado `09380ad`. A linha 80 ainda diz "Vídeo de 3 min ainda não gravado/linkado", e a linha 64 diz que o comentário-lembrete está no README. O link entrou em `b06a1a6`, foi trocado em `559ca8a`, e o HEAD é `559ca8a`. Quem corrige é o time, com `/registrar rodar-web`, que mexe só no `rodar-ideas` e não no repo congelado.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Os 4 endereços públicos e o `/health` deram 200. As telas são as mesmas desde `5a27acd`: entrada sem login, R$ 525 no primeiro segundo, OCOREN com erros tratados e aviso quando falta voz. Não sobe para 9: não vi o vídeo, não há registro de tour completo com ligação real na URL pública e o saldo de voz, que é o primeiro clique recomendado, segue sem confirmação desde a autenticação nova no backend. |
| H2 | Implementação técnica | 8 | Nada mudou no código. A CI roda lint, typecheck, 186 testes, build e e2e com Playwright. A versão em texto sai dos mesmos locales da página. LiveKit, SSE, Google Routes e EDI continuam bem usados. Não chega a 9: `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o OCOREN não tem teste contra o backend real, há chunk acima de 500 kB e `HomeField` não tem teste de componente. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O vídeo novo é público ou não listado; a duração e o conteúdo precisam de humano. |
| | **Total do repo** | **16/20** | Igual ao anterior. Trocar o link não muda o que o produto faz. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 04:22 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21–22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados são placeholders E.164. O mascaramento do número do visitante é do backend e não foi verificado aqui |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | `559ca8a` é de 30/11 23:09. Nenhum push a partir de 00h00 |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | *O que é simulado*, login simulado e Keycloak como protótipo |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Vercel e `/health` do backend deram 200 |
| S5 | Link do vídeo de até 3 min no README | OK no link; duração e igualdade com o formulário **precisam de humano** | `README.md:47` aponta `youtu.be/88lBMsY6Y_I`, o oEmbed responde 200 (não é privado) |

## Maior retorno

1. **Antes das 23h59, conferir que o link do vídeo no formulário do Hack Brasil é `youtu.be/88lBMsY6Y_I`, que dura no máximo 3:00 e que abre em aba anônima.** Isso é no painel, sem commit. Assim **não se perde S5/X7**, e o H4 do projeto fica protegido. Se o vídeo passar de 3 min, quem decide é o time: republicar o vídeo mais curto com o mesmo ID não é possível, então o único jeito de corrigir é subir um novo e trocar o link no formulário, com um último push no README antes das 23h59. Sem esse caso, nenhum push.
2. **Agora, na URL pública e em aba anônima, fazer um tour completo em "Começar com voz", com ligação real.** Se a voz falhar, recarreguem o crédito do LiveKit ou da OpenAI. Isso não exige commit, vale para todo o período de avaliação e **evita H1 8→7 (−1)**. Depois de 23h59, não troquem a recomendação do README: resolvam só no provedor.
3. **Até a final, acompanhar o saldo dos provedores de voz e manter Vercel, backend e vídeo no ar.** Na final presencial, abram o pitch com o tour completo funcionando ao vivo. Se o tour completo com ligação real ficar provado (no vídeo ou ao vivo), **H1 8→9 = +1**.

## Observações

- O título público do vídeo ("hackbrasil 2026 v3 legendado") pode ser trocado no YouTube sem commit, por exemplo para "RODAR: caminhão parado na doca, avisado antes". Ele também é igual ao do vídeo antigo, o que confunde. Vale tirar o antigo de circulação ou deixar o título dele diferente.
- O YouTube pediu verificação anti-robô ao IP da CI. Por isso esta avaliação não consegue ler a duração do vídeo. Não é um defeito do vídeo.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). `/registrar` e `/judge` escrevem só no `rodar-ideas`, que não é submetido, e podem seguir.
