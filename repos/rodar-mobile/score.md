# Judge: rodar-mobile, 2026-11-30 19:02

Gatilho: push na main de rodar-mobile acf2440 por HenryFacens. Commit avaliado: acf2440.

**Nota do repo: 14 / 20** (H1+H2)

Faltam 4h57m para 30/11 às 23h59 (UTC−3). Eliminatórios que se checam por repo: 0 FALHAS e 1 RISCO (o vídeo de 3 min não existe). A nota anterior era 13/20, no commit `cd9f62e` de 28/11. Desde lá, o único arquivo alterado é o `README.md` (`git diff --stat cd9f62e acf2440`: 1 arquivo, +21/−10). Sobe 1 ponto porque o link da demo, que dava 404, agora abre.

## Alertas

- **RISCO S5 (o único que sobra e o mais urgente):** o README continua sem o link do vídeo de até 3 min. O lembrete ainda está na linha 49 (`<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`). Os vídeos que existem são o `tour.mp4` (1 min, no modo Mock, com voz simulada) e o tour do rodar-web. O README manda o júri ao rodar-web ("vídeo de apresentação" em *Comece por aqui*). Se o vídeo estiver linkado só lá, este repo passa, mas o `check-rules.sh` continua marcando RISCO aqui. Basta uma linha.
- **S4 resolvido:** o link "Abrir o app no navegador" agora aponta para `rodar-web-beta.vercel.app/dashboard/mobile-demo` (HTTP 200), com `/mobile-web` como alternativa (200). O backend em produção (`d3fy4m7zwukr3x.cloudfront.net/docs` e `/health`) também responde 200. Só conferi o status HTTP, não a tela nem a voz. **Ressalva:** a demo no ar é uma reimplementação dentro do rodar-web, não o build web deste código. O Pages deste repo (`rodarglobal.github.io/rodar-mobile`) ainda dá 404, mas já não aparece como link para o júri. Um jurado que compare o código com a demo pode perceber a diferença.
- **STATUS desatualizado:** `repos/rodar-mobile/STATUS.md` é do commit `7cc5f45` e se contradiz em quatro pontos:
  - na seção 1, o link da demo é o `/mobile-web`, mas o README atual usa `/dashboard/mobile-demo`;
  - em "O que já está entregue", aparece "demo pública no GitHub Pages", mas o Pages dá 404;
  - na última linha, diz que a migração para LiveKit "não foi testada em dispositivo real", mas a seção 2 do mesmo arquivo cita o e2e 20/20;
  - fala em "136 testes" e "575", mas o código tem 140 testes e o README diz 839.
  Falta rodar `/registrar rodar-mobile`.
- **Promessa no README:** a linha 477 diz "tag `v0.1.0-entrega` quando a entrega for fechada", e o repo não tem nenhuma tag. Não desclassifica, mas é uma promessa visível não cumprida. Depois de 23h59 já não dá para corrigir.
- **Higiene (não é eliminatório):** `scripts/e2e/__pycache__/celular.cpython-312.pyc` continua versionado, e há uma pasta `.idea/` versionada.

## Saída de `sh scripts/check-rules.sh ../rodar-mobile` (resumo)

- X1 OK (primeiro commit em 22/11/2026 04:22) · X4 OK (público, não é fork, criado em 2026-11-22) · X3 OK (LICENSE MIT) · X6 OK (nenhum `.env`, nenhuma credencial) · X7/X8 OK (main em dia com o remote).
- S4/S5: instruções de execução, dependências, link de demo HTTPS, simulado e terceiros declarados estão OK. **RISCO:** o README não tem o link do vídeo de até 3 min.
- Prazo: **RISCO**, faltam 4h57m.
- Checagens humanas pendentes: X2, X9, X10, S1, S3, S4 (demo no ar), S5 (vídeo) e S6.
- Resultado: **0 FALHAS, 2 RISCOS.** Nesta avaliação, conferi por `curl` que os links do README respondem (200). O 404 da rodada anterior não existe mais.

## Checks da CI (rodados aqui no commit acf2440)

| Check | Resultado |
|---|---|
| `npm test` (Vitest) | **140 passaram**, 3,4 s |
| `npm run typecheck` | sem erros |
| `npm run lint` | sem erros nem avisos |

O `ci.yml` roda lint, typecheck e testes em cada push na main e em cada PR. O e2e no celular (`scripts/e2e/celular.py`) fica fora da CI porque precisa de um aparelho físico, e isso está declarado.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Sobe de 6 para 7. No modo Mock, o escopo do app está completo: login, retirada por voz, mapa, aviso ao recebedor a 8 km, check-in, fila com franquia e estadia, documentos e fila offline. Quando falta um módulo nativo, o app cai para o Mock. A voz real tem prova num aparelho: um e2e de 20 de 20 etapas por voz, num Galaxy A15, que achou e corrigiu duas falhas (`8d52a95` e `4bd8793`, ambas com teste). Agora o júri tem uma demo pública no ar (200) e um backend em produção na AWS. Não passa de 7 por três motivos: (1) o júri não vê este código rodando, porque a demo do navegador é a do rodar-web, e a voz real deste app só aparece em 4 capturas estáticas; (2) o e2e foi feito contra um backend local, e não contra a AWS; (3) a wake word, o GPS real e o ruído de cabine não foram testados num aparelho. Sem o vídeo, a voz real nativa fica invisível. |
| H2 | Implementação técnica | 7 | O código não mudou desde a última avaliação. São 140 testes, e typecheck e lint estão limpos. O contrato `VoiceSession`/`voiceFactory` está isolado, com adaptadores Mock e LiveKit. A outbox SQLite é FIFO e idempotente, tem 11 testes com SQLite de verdade, e a arquitetura é organizada por domínio, com o `agentBus`. O e2e com adb, TTS e verificação pelo estado do backend é uma integração não trivial e bem usada. Não sobe para 8: o `useTrip.ts` tem 1549 linhas e o `useVoice.ts` tem cerca de 770, os hooks e as telas não têm teste, o `app.config.ts` não declara o plugin Expo do LiveKit, e há um `.pyc` versionado. |
| H3 | Impacto | — | Avaliado no projeto. |
| H4 | Comunicação | — | Avaliado no projeto. |
| | **Total** | **14/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 04:22. O README cita "21–22/11/2026" como início do *AvisAI*. A menção ao evento anterior saiu em `b02e5f4`, por decisão do time registrada em `decisoes.md`. Confira se esse trabalho de 21/11 não tem código fora dos commits deste repo (X2, precisa de humano) |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Hoje está público. Precisa continuar assim até 15/12 |
| X6 | Sem dados pessoais reais | OK | Os dados são fictícios (`Carlos Andrade`, `RST-4B21`, e-mails `.test`). Nenhum telefone ou CPF no código |
| — | Segredo no git | OK | Nenhum `.env` versionado, só o `.env.example` com placeholders. A chave do Maps é injetada no prebuild |
| — | Mocks e terceiros declarados no README | OK | Seções *O que é simulado* e *Dependências e componentes preexistentes* completas. O Keycloak aparece como "protótipo pendente" |
| S4 | Link da demo no README | OK | `/dashboard/mobile-demo` e `/mobile-web` respondem 200. Não conferi a tela, então precisa de humano |
| S5 | Link do vídeo no README | **RISCO** | Ausente. O lembrete está na linha 49 |

## Maior retorno

1. **Colar o link do vídeo de 3 min na linha 49 do README**, o mesmo do rodar-web, num link público e sem login. Fecha o S5 em 1 minuto de trabalho. Se o vídeo mostrar uns 20 s do app nativo no A15 com voz real (retirada ou chegada por voz e estadia em R$), a voz real fica visível para o júri e o H1 se sustenta em 7. Sem isso, se a demo cair, o H1 volta para 6. Do mesmo jeito, o vídeo segura +1 no H1.
2. **Remover do README a promessa da tag `v0.1.0-entrega` (linha 477)**, ou criar a tag antes das 23h59. No mesmo commit, apagar o `.pyc` e acrescentar `__pycache__/` ao `.gitignore`. Isso não muda a nota, mas tira duas coisas que um júri técnico nota. Faça o push antes de 23h59, depois de abrir os links do README num navegador.
3. **Rodar `/registrar rodar-mobile`** (no `rodar-ideas`, não no código) para alinhar o STATUS: link da demo, 140 testes, e2e feito e Pages fora do ar. Não muda a nota do repo, mas o `STATUS.md` do projeto e o roteiro do vídeo usam esses números. **Não** refatore o `useTrip.ts` agora: H2 7→8 = +1 em tese, mas faltam menos de 5h e o risco de quebrar a demo é maior do que o ganho.

Nenhum commit nos repositórios de código de 01/12 a 12/12 (X8). Depois das 23h59, só slides, ensaio e manter a demo no ar.

## Observações

- Instalei o `node_modules/` aqui (`npm ci --ignore-scripts`) só para rodar os checks. Ele está no `.gitignore`.
- Não reexecutei o e2e no celular, porque a CI não tem aparelho. Os 20/20 vêm de `docs/E2E-CELULAR.md` e das capturas versionadas.
- O README cita 839 testes (515 no backend, 184 no web, 140 no mobile). Só conferi os 140 do mobile. Os outros números estão fora do escopo deste modo.
- A demo do navegador oferece "ligar para o seu celular". Segundo o README, o número só é usado para discar e o backend guarda só a forma mascarada. Isso não expõe dado de terceiros na demo (X6), mas convém que o vídeo e a demo deixem isso claro para o júri.
- A wake word, o GPS real e a voz com ruído de cabine continuam sem teste num aparelho e precisam de um humano.
