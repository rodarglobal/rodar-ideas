# Judge: rodar-mobile, 2026-11-28 12:33

Gatilho: push na main de rodar-mobile cd9f62e por HenryFacens. Commit avaliado: cd9f62e.

**Nota do repo: 13 / 20** (H1+H2)

Faltam 2d11h para 30/11 às 23h59 (UTC−3). Eliminatórios checáveis por repo: 0 FALHAS, 2 RISCOS (a demo do README dá 404 e o vídeo de 3 min não existe). Nota anterior: 12/20 (commit `91ad99e`, 01:07 de hoje). Sobe 1 ponto porque a voz real agora tem prova em aparelho.

## Alertas

- **RISCO S4 (continua, é o mais urgente):** o link "Abrir o app no navegador" do README (linhas 31 e 261), `https://rodarglobal.github.io/rodar-mobile/`, ainda devolve **404 "Site not found · GitHub Pages"** (conferido por `curl` nesta execução). O `check-rules.sh` marca "OK link demo HTTPS" porque só confere se o link está no texto, não se ele abre. A mesma versão simulada do app responde em `https://rodar-web-beta.vercel.app/mobile-web` (HTTP 200, só conferi o status, não a tela). Resolver tem duas saídas: ativar Settings → Pages → Source: GitHub Actions e rodar de novo o `Demo (GitHub Pages)`, ou trocar o link do README pelo do Vercel. O júri não instala nada (item 7.4). Se clicar hoje, cai numa página de erro do GitHub.
- **RISCO S5:** o README não tem o link do vídeo de até 3 min. O lembrete continua na linha 38 (`<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`). O único vídeo do repo é o `tour.mp4` (1 min), gravado no **modo Mock, com voz simulada**.
- **O risco da voz real caiu (era RISCO H1 no score anterior).** O commit `7ac6503` traz um e2e no celular ([`docs/E2E-CELULAR.md`](https://github.com/rodarglobal/rodar-mobile/blob/main/docs/E2E-CELULAR.md), `scripts/e2e/celular.py`). Ele rodou num Galaxy A15 com Android 14, Dev Build, voz LiveKit real e backend local, e passou 20 de 20 etapas, todas feitas por voz. Isso responde à dúvida sobre o setup nativo do LiveKit, que o `app.config.ts` continua sem declarar como plugin: o Dev Build funcionou. O teste também achou e corrigiu dois defeitos reais: a conversa caía a cada fala proativa (`8d52a95`, com teste) e a estadia final ficava atrasada na tela (`4bd8793`). A prova vale para o time, não para o júri. O relatório de execução fica numa pasta ignorada pelo git, e o que está versionado são o documento e 4 capturas JPG. Sem vídeo, o júri não vê a voz real.
- **STATUS desatualizado:** `repos/rodar-mobile/STATUS.md` (commit `55935a9`) se contradiz em quatro pontos:
  - na última linha, diz que "a migração para LiveKit **não foi testada em dispositivo real**", mas a seção 2 do mesmo arquivo dá a voz como Ok com o e2e 20/20;
  - fala em "136 testes" e em "575 (318 + 127 + 130)", enquanto o código tem **140** e o README diz 724 (438 + 146 + 140);
  - lista "demo pública no GitHub Pages" em "O que já está entregue", mas a seção 1 do próprio STATUS a marca como 404;
  - só sobre o README: na seção *O que é simulado* (linha 376), o README ainda diz que o backend "ainda não valida" o token do Keycloak, e o STATUS diz que a autorização é Ok (não reconferi no backend).
  Falta rodar `/registrar rodar-mobile`.
- **Higiene (não é eliminatório):** `scripts/e2e/__pycache__/celular.cpython-312.pyc` está versionado. O commit `55935a9` adiciona `buffer@6` "sem import no código". Nenhum dos dois pesa na nota, mas um júri que olha o diff nota.

## Saída de `sh scripts/check-rules.sh ../rodar-mobile` (resumo)

- X1 OK (primeiro commit em 22/11/2026 04:22) · X4 OK (público, não fork, criado 2026-11-22T04:25:28Z) · X3 OK (LICENSE) · X6 OK (sem `.env` versionado, sem padrão de credencial) · X7/X8 OK (main em dia com o remote) · Prazo: faltam 2d11h.
- S4/S5: instruções de execução, dependências, link de demo HTTPS (só a presença no texto), simulado e terceiros OK. **RISCO:** README sem link do vídeo de até 3 min.
- Resultado: **0 FALHAS, 1 RISCO.** Esta avaliação acrescenta 1 RISCO que o script não vê: o link da demo dá 404.

## Checks da CI (rodados aqui no commit cd9f62e)

| Check | Resultado |
|---|---|
| `npm test` (Vitest) | **140 passaram**, 20 arquivos, 2,7 s |
| `npm run typecheck` | sem erros |
| `npm run lint` | 0 erros, 0 avisos |

O `ci.yml` roda lint, typecheck e testes em cada push na main e em cada PR. O e2e no celular fica fora da CI, o que é declarado e justificado: ele precisa de um aparelho físico.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Sobe de 5 para 6. O escopo do app está completo no modo Mock: login, viagem, retirada por voz, mapa, aviso a 8 km, check-in, fila com franquia e estadia, documentos e fila offline, com fallback para Mock quando falta módulo nativo. A voz real agora tem prova em aparelho: no e2e 20/20, a viagem foi da retirada à descarga por voz, com o CCO assumindo a Task e a estadia (R$ 405,00) vindo do backend. O teste ainda achou e corrigiu duas falhas. A rubrica de 7-8 pede "demo pública no ar", e o link da demo deste README dá 404. A voz real só rodou contra um backend local, com túnel `trycloudflare` que muda a cada reinício. E o único vídeo é Mock. A wake word e o GPS real seguem sem teste em aparelho, segundo o próprio STATUS. Hoje, a voz real só aparece para o júri em 4 capturas estáticas. |
| H2 | Implementação técnica | 7 | São 140 testes (eram 130), e os novos cobrem `agentParticipant`, `backendSync`, `drivingMode`, `geo` e comandos de voz. Typecheck e lint estão limpos. O contrato `VoiceSession`/`voiceFactory` segue isolado. O e2e (`celular.py`, só com a biblioteca padrão do Python + adb) é uma integração não trivial e bem usada: valida o caminho microfone → WebRTC → LiveKit → STT → LLM → ferramenta no backend, confere pelo estado do backend e não pela tela, e evita ligação PSTN real. A regra extraída em `agentParticipant.ts` é pequena, documentada e testada. Não sobe para 8: `useTrip.ts` continua crescendo (1549 linhas, eram 1510) e `useVoice.ts` tem 768; os hooks e as telas seguem sem teste; o `app.config.ts` não declara o plugin Expo do LiveKit, o que deixa o build nativo dependente de um passo que não está documentado como tal; e há um `.pyc` e uma dependência sem uso versionados. |
| H3 | Impacto | — | Avaliado no projeto. |
| H4 | Comunicação | — | Avaliado no projeto. |
| | **Total** | **13/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026. A origem no UNMUTE by Agora (21 e 22/11) está declarada no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Hoje é público. Manter assim até 15/12 |
| X6 | Sem dados pessoais reais | OK | O e2e usa e-mails fictícios (`marina@rotasul.test`, `cco@avisai.test`), e as capturas do e2e são do app com dados de demonstração. Nenhum telefone ou CPF no código. Um e-mail corporativo de autor aparece no metadado dos commits, o que é normal no git e não está na demo |
| — | Segredo no git | OK | Nenhum `.env` versionado, só o `.env.example` com nomes. O `celular.py` pega o token pela API (`/auth/sso`) e não tem chave no código |
| — | Mocks e terceiros declarados no README | OK | LiveKit em "Dependências" e em "O que é simulado". O e2e declara voz sintética, GPS simulado e backend local |
| S4 | Link da demo no README | **RISCO** | O link existe, mas dá 404. Alternativa no ar: `rodar-web-beta.vercel.app/mobile-web` (200) |
| S5 | Link do vídeo no README | **RISCO** | Ausente. O lembrete está na linha 38 |

## Maior retorno

1. **Consertar o link da demo hoje.** Ativar a Pages (Settings → Pages → Source: GitHub Actions) e rodar o workflow por `workflow_dispatch`, sem commit. Se não der, trocar o link das linhas 31 e 261 pelo `https://rodar-web-beta.vercel.app/mobile-web` e abrir no celular para conferir que o app aparece. Fecha o RISCO S4: H1 6→7 = +1.
2. **Gravar o vídeo de 3 min com o trecho da voz real e pôr o link na linha 38.** O e2e já provou que funciona: basta filmar a tela do A15 numa rodada (retirada, chegada e descarga por voz, com a estadia em R$ no fim) e encaixar esse trecho no vídeo do projeto. Fecha o S5 e transforma uma prova interna em algo que o júri vê. Também sustenta H1 7 (sem vídeo, a nota volta para 6 se a demo cair) e é a prova de acessibilidade de que H3 e H4 dependem no projeto.
3. **Arrumar o que o júri confere e quebrar um pedaço de `useTrip.ts`.** Na parte de higiene, sem efeito na nota: tirar o `.pyc` e o `buffer` sem uso, declarar `@livekit/react-native-expo-plugin` no `app.config.ts` (ou documentar no README como o Dev Build configura o LiveKit), corrigir a linha 376 sobre o Keycloak e apagar a frase da tag `v0.1.0-entrega` (linha 466) ou criar a tag. Depois rodar `/registrar rodar-mobile`. Se sobrar tempo, extrair de `useTrip.ts` a parte de GPS e estadia como função pura, com 2 ou 3 testes: H2 7→8 = +1.

Tudo isso até 30/11 às 23h59. De 01/12 a 12/12 o repo fica congelado (X8): nenhum commit.

## Observações

- O `node_modules/` foi instalado aqui (`npm ci --ignore-scripts`) só para rodar os checks. Ele está no `.gitignore`.
- O e2e não foi reexecutado nesta avaliação (não há aparelho na CI). Os 20/20 vêm do documento e das capturas versionadas, e os commits de correção que o teste gerou (`8d52a95`, `4bd8793`) têm testes unitários que passam aqui.
- O README agrega números dos outros repos (438 no backend, 146 no web). Não os conferi: fora do escopo deste modo.
- A escolha de manter a ligação de aproximação (R2) incondicional, por causa da decisão do TJMT, está bem registrada em `decisoes.md`. A afirmação jurídica não foi conferida e não pesa na nota.
- A wake word, o GPS real e a voz com ruído de cabine continuam sem teste em aparelho: precisam de um humano.
