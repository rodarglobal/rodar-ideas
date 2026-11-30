# Judge: rodar-mobile, 2026-11-30 19:53

Gatilho: push na main de rodar-mobile 647743f por HenryFacens. Commit avaliado: 647743f.

**Nota do repo: 14 / 20** (H1+H2)

Faltam 4h06m para 30/11 às 23h59 (UTC−3). Eliminatórios que se checam por repo: 0 FALHAS e 1 RISCO (o link do vídeo de 3 min continua fora do README). A avaliação anterior deu 14/20, no commit `acf2440`, às 19:02 de hoje. Desde lá só mudou o `README.md` (`git diff --stat acf2440 647743f`: 1 arquivo, +3/−3, em 3 commits de docs): entrou o link para `/llms.txt`, a frase de apresentação ficou mais longa e a contagem de testes passou de 839 para 841. O código não mudou, então a nota fica igual.

## Alertas

- **RISCO S5 (o mais urgente, pela terceira rodada seguida):** o README ainda não tem o link do vídeo de até 3 min. O lembrete segue na linha 49 (`<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`). O `/llms.txt` que acabou de ser linkado também não cita vídeo nenhum (`grep` por "vídeo" e "youtu" não acha nada). Os três últimos pushes foram ajustes de texto. Nenhum deles fechou o único item que o `check-rules.sh` marca. Basta uma linha.
- **Ressalva sobre a demo (S4):** os quatro links conferidos respondem 200: `/dashboard/mobile-demo`, `/mobile-web`, `/llms.txt` e o `/health` do backend. Só conferi o status HTTP, não a tela nem a voz. A demo do navegador é uma reimplementação no rodar-web, não o build web deste código. O Pages deste repo continua com 404, mas não aparece como link.
- **STATUS desatualizado:** `repos/rodar-mobile/STATUS.md` ainda é do commit `7cc5f45`. Ele diz "demo pública no GitHub Pages" (404), usa o link `/mobile-web` como principal (o README usa `/dashboard/mobile-demo`), fala em "136 testes" e no total "575" (o código tem 140, e o README diz 841) e afirma que o LiveKit "não foi testado em dispositivo real", o que contradiz o e2e 20/20 da seção 2 do mesmo arquivo. Falta rodar `/registrar rodar-mobile`.
- **Promessa no README:** a linha 477 diz "tag `v0.1.0-entrega` quando a entrega for fechada", e o repo não tem nenhuma tag (`git tag` vazio). Depois das 23h59 já não dá para corrigir.
- **Higiene (não é eliminatório):** continuam versionados o `scripts/e2e/__pycache__/celular.cpython-312.pyc` e a pasta `.idea/`, com 6 arquivos.

## Saída de `sh scripts/check-rules.sh ../rodar-mobile` (resumo)

- X1 OK (primeiro commit em 22/11/2026 04:22) · X4 OK (público, não é fork, criado em 2026-11-22) · X3 OK (LICENSE) · X6 OK (nenhum `.env` versionado, nenhum padrão de credencial) · X7/X8 OK (main em dia com o remote).
- S4/S5: instruções de execução, dependências, link de demo HTTPS, simulado e terceiros declarados estão OK. **RISCO:** o README não tem o link do vídeo de até 3 min.
- Prazo: **RISCO**, faltam 4h06m.
- Resultado: **0 FALHAS, 2 RISCOS.**

## Checks da CI

O código é idêntico ao de `acf2440`, porque só o `README.md` mudou. Por isso não rodei os checks de novo e mantenho os resultados da rodada anterior: `npm test` com **140 testes passando**, `npm run typecheck` sem erros e `npm run lint` sem erros nem avisos. O `ci.yml` roda lint, typecheck e testes em cada push na main e em cada PR. O e2e no celular (`scripts/e2e/celular.py`) fica fora da CI porque precisa de um aparelho, e isso está declarado.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Não mudou. No modo Mock, o escopo do app está completo: login, retirada por voz, mapa, aviso ao recebedor a 8 km, check-in, fila com franquia e estadia, documentos e fila offline. Quando falta um módulo nativo, o app cai para o Mock. A voz real tem prova num aparelho (e2e de 20 de 20 etapas por voz num Galaxy A15, que achou e corrigiu duas falhas em `8d52a95` e `4bd8793`). A demo pública e o backend na AWS respondem 200. Não passa de 7 por três motivos: o júri não vê este código rodando (a demo é a do rodar-web, e a voz nativa só aparece em capturas estáticas); o e2e foi feito contra o backend local, e não contra a AWS; e a wake word, o GPS real e o ruído de cabine não foram testados num aparelho. Sem o vídeo, a voz nativa fica invisível para o júri. |
| H2 | Implementação técnica | 7 | O código não mudou. São 140 testes, com typecheck e lint limpos. O contrato `VoiceSession`/`voiceFactory` está isolado, com adaptadores Mock e LiveKit. A outbox SQLite é FIFO e idempotente, com testes em SQLite de verdade. A organização é por domínio, com o `agentBus`, e o e2e com adb, TTS e verificação pelo estado do backend é uma integração não trivial. Não sobe para 8 porque o `useTrip.ts` tem cerca de 1550 linhas e o `useVoice.ts` cerca de 770, os hooks e as telas não têm teste, o plugin Expo do LiveKit não está declarado e há um `.pyc` e uma pasta `.idea/` versionados. |
| H3 | Impacto | — | Avaliado no projeto. |
| H4 | Comunicação | — | Avaliado no projeto. |
| | **Total** | **14/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 04:22. Um humano precisa confirmar que o trabalho de 21–22/11 citado no README (*AvisAI*) não tem código fora deste histórico (X2) |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Está público hoje e precisa continuar assim até 15/12 |
| X6 | Sem dados pessoais reais | OK | Dados fictícios (`Carlos Andrade`, `RST-4B21`, e-mails `.test`). A ligação da demo usa o número só para discar e guarda apenas a forma mascarada, como o README declara |
| — | Segredo no git | OK | Nenhum `.env` versionado, só o `.env.example` com placeholders |
| — | Mocks e terceiros declarados no README | OK | As seções *O que é simulado* e *Dependências e componentes preexistentes* estão completas |
| S4 | Link da demo no README | OK | Links com HTTP 200. A tela e a voz precisam de um humano |
| S5 | Link do vídeo no README | **RISCO** | Ausente. O lembrete está na linha 49 |

## Maior retorno

1. **Colar o link do vídeo de 3 min na linha 49 do README**, o mesmo do rodar-web, público e sem login, e pôr o mesmo link no `/llms.txt`. Fecha o S5 e é o único RISCO de submissão que sobra neste repo. Se o vídeo mostrar uns 20 s do app nativo com voz real (retirada ou chegada por voz e estadia em R$), o H1 se sustenta em 7. Sem o vídeo, se a demo cair na avaliação, o H1 cai para 6. Ganho: segura +1 em H1 e tira o risco de submissão.
2. **No mesmo commit, antes das 23h59:** tirar a promessa da tag `v0.1.0-entrega` (linha 477) ou criar a tag, apagar o `.pyc` e a pasta `.idea/` e acrescentar `__pycache__/` e `.idea/` ao `.gitignore`. Não muda a nota (H2 fica em 7), mas tira três coisas que um jurado técnico percebe ao abrir o repo.
3. **Rodar `/registrar rodar-mobile`** (no `rodar-ideas`, não no código) para alinhar o STATUS: link da demo, 140 testes, 841 no total, e2e feito e Pages fora do ar. Não muda a nota do repo, mas o `STATUS.md` do projeto e o roteiro do vídeo usam esses números. **Não** refatore o `useTrip.ts` agora: em tese daria H2 7→8 = +1, mas faltando 4h o risco de quebrar a demo é maior do que o ganho.

Nenhum commit nos repositórios de código de 01/12 a 12/12 (X8). Depois das 23h59, só slides, ensaio e manter a demo no ar.

## Observações

- Desde o último score houve três pushes, todos só de texto no README. Com menos de 4h para o prazo, o próximo push precisa ser o do vídeo.
- O README agora soma 841 testes (515 no backend, 186 no web, 140 no mobile). Só conferi os 140 do mobile.
- Não reexecutei o e2e no celular, porque a CI não tem aparelho. Os 20/20 vêm de `docs/E2E-CELULAR.md` e das capturas versionadas.
- A wake word, o GPS real e a voz com ruído de cabine continuam sem teste num aparelho e precisam de um humano.
