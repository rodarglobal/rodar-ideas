# Judge: rodar-web, 2026-11-30 16:41

Gatilho: push na main de rodar-web d8041b4 por HenryFacens. Commit avaliado: d8041b4.

**Nota do repo: 16 / 20** (H1+H2)

Desde o score de `4d9ea6f` (16/20, 30/11 10:21), entrou só um commit de documentação (`ca370a0`), trazido pelo merge `d8041b4`. Ele muda apenas o `README.md`, com +25/−5 linhas:

- Nova seção **"Comece por aqui"**, que declara o rodar-web como repositório principal da submissão. Ela traz uma tabela com os papéis dos três repos e outra com os **links no ar** e o que esperar de cada um: landing, `/dashboard/mobile-demo` com voz e ligação real, painel DEMO/LIVE, login simulado e backend AWS com `/docs` e `/health`.
- A linha "Demo no ar" de *Para o júri* agora aponta para os cinco destinos.
- O README passa a dizer que o deploy da Vercel tem `VITE_API_BASE_URL` apontando para o backend em produção e que, mesmo assim, sempre abre na Demo. Antes dizia "modo Demo, não chama API real".
- O comentário do vídeo mudou de lugar e de texto: agora é `<!-- Vídeo de apresentação (YouTube): incluir a linha aqui. -->`, em `README.md:47`. **Continua sem link.**

O comportamento, os testes e a CI não mudaram. Não rodei de novo a suíte, que deu 184/184 em `4d9ea6f`, porque o diff é só de Markdown.

**Conferido agora, de fora:**

- `curl` em `/home`, `/dashboard`, `/dashboard/mobile-demo` e `/mobile-web` deu 200 nos quatro. Como é SPA, isso prova que o site está no ar, não que as telas renderizam.
- As rotas citadas no README existem em `src/app/router.tsx:95,108`. Os textos "Começar com voz", "Perguntar ao AvisAI" e "Seguir sem ligação" existem em `src/assets/locales/pt-BR.json` e `src/services/livekit/tourVoice.ts`.
- O `/health` do backend responde `banco_ok: true`, `livekit_configurada`, `twilio_configurado`, `sip_configurado` e `demo_ligacao` true. Isso mostra configuração, não saldo de crédito.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 2 RISCOS.**

- X1, X3 e X4: OK. A licença existe, o repo é público, não é fork e o primeiro commit é de 22/11/2026 04:22.
- S4/S5: o script marca OK, inclusive para o link do vídeo. **Para S5, isso é falso positivo** (ver *Alertas*).
- X6: nenhum `.env` nem credencial. É RISCO por possível CPF ou telefone em `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São placeholders E.164 (`+5511999999999`).
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 7h18m.

## Alertas

- **RISCO S5/X7: o vídeo de 3 min continua sem link, faltando 7h18m.** O check-rules passou a dizer OK, mas o que ele achou foi o comentário HTML `README.md:47` ("Vídeo de apresentação (YouTube)") ou os `tour.mp4` de 1 min. Nenhum dos dois é o vídeo da submissão. Não confiem no OK do script para este item.
- **A demo com voz agora é a porta de entrada que o README recomenda.** A seção nova manda o jurado para `/dashboard/mobile-demo` e pede "Começar com voz", e promete uma ligação "de verdade". Se a voz ou a telefonia estiverem sem crédito, como registrava o `STATUS.md`, o primeiro clique do jurado mostra o aviso `rodar.voz_indisponivel`. Promessa no README que falha na mão do júri pesa mais que promessa nenhuma: com voz indisponível na avaliação, **H1 8→7**.
- **Promessa do README que eu não pude verificar:** "`VITE_API_BASE_URL` apontando para o backend em produção". A variável fica na Vercel, fora do git. Se ela não estiver configurada, o seletor **Conectar ao modo ao vivo** e a voz falham. Alguém precisa testar o modo LIVE na URL pública hoje.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` continua com o commit verificado `4d9ea6f`. As linhas 81 e 148 dizem que "a demo publicada roda no modo Demo", o que contradiz o README novo, que fala do backend ligado e do seletor LIVE. A linha 78 trata a voz real na URL pública como "não reconferido". Quem corrige é o time, com `/registrar rodar-web`, por commit em `rodar-ideas`, não no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | O comportamento é o mesmo de `5a27acd`/`4d9ea6f`: entrada sem login, R$ 525 de estadia no primeiro segundo, OCOREN com erros tratados, aviso quando falta voz e as quatro URLs públicas com 200. O README novo deixa claro por onde o jurado entra e o que deve esperar, e isso reduz o risco de ele se perder. Mas a nota é de execução, e a execução não mudou. Não sobe para 9 porque não existe o vídeo de 3 min, porque não há registro de tours completos com ligação real na URL pública e porque o saldo de voz não está confirmado. |
| H2 | Implementação técnica | 8 | Nada mudou no código. A CI roda lint, typecheck, 184 testes, build e e2e com Playwright. `features/edi` está bem isolado, e LiveKit, SSE, Google Routes e EDI são integrações não triviais e bem usadas. Não chega a 9 porque `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o contrato OCOREN não tem teste contra o backend real e `fieldReportStay`/`HomeField` não têm teste. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O README ficou mais fácil de seguir para quem não é de logística (glossário e "Comece por aqui"), mas o vídeo, que é o que conta, ainda falta. |
| | **Total do repo** | **16/20** | Igual ao anterior. O commit é só de documentação. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 04:22 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | `README.md:406` diz que o projeto começou como AvisAI em 21–22/11/2026, depois da abertura, com o histórico todo no repo. O texto não diz onde o projeto começou (ver o score anterior) |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados são placeholders E.164. O README declara que o número do visitante só é usado para discar e fica mascarado no backend. Não verifiquei isso aqui, porque é do backend |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | "O que é simulado" e a nota sobre o login simulado na tabela nova |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e o SIP/Twilio do backend |
| S4 | Link de demo HTTPS no README | OK | 5 links, 4 conferidos com 200, mais o backend `/health` |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente. `README.md:47` é um comentário HTML. O OK do script é falso positivo |

## Maior retorno

1. **Gravar o vídeo de até 3 min sobre `d8041b4` em produção, publicar no YouTube sem login e trocar o comentário `README.md:47` por uma linha com o link. Esse deve ser o último push deste repo, antes das 23h59.** Abram explicando em uma frase o caminhão parado na doca, entrem por `/dashboard/mobile-demo` com voz, mostrem a ligação ao recebedor e terminem nos R$ 525 e no OCOREN. Isso fecha S5/X7. **H1 8→9 = +1**, e é o maior peso no H4 do projeto.
2. **Confirmar o saldo de voz e telefonia e fazer 3 tours completos com "Começar com voz" e ligação real na URL pública, além de testar "Conectar ao modo ao vivo".** O README agora promete essas duas coisas logo na entrada. Isso **evita H1 8→7 (−1)**. Se não der para garantir o crédito até 12/12, troquem hoje a recomendação da tabela "Links no ar" para começar por **Só texto**, que funciona sem crédito.
3. **Testar o download do OCOREN no modo LIVE contra o backend publicado, ou deixá-lo fora do vídeo.** Se o contrato divergir, o erro aparece na frente do júri: **evita H2 8→7 (−1)** e protege o argumento de integração do H3 do projeto.

## Observações

- A mudança é boa para a leitura de um jurado de produto ou de dados: uma porta de entrada, links com expectativa e o glossário logo no começo. Ela não pontua sozinha na rubrica, mas reduz a chance de o jurado abrir `/login` e desistir.
- O README continua longo, com mais de 400 linhas. Quem não instala nada lê só "Comece por aqui" e "Para o júri", e essas duas seções estão no lugar certo.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). A demo e o backend precisam ficar no ar durante a avaliação. Não mexam nas variáveis da Vercel nem no ECS sem necessidade, e acompanhem o saldo dos provedores de voz, porque é o único ponto que pode quebrar sem commit.
