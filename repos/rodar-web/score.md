# Judge: rodar-web, 2026-11-30 18:53

Gatilho: push na main de rodar-web 17c8489 por HenryFacens. Commit avaliado: 17c8489.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`d8041b4`, 16/20, 30/11 16:41), entraram dois commits de documentação, trazidos pelos merges `75fd987` e `17c8489`. Os dois mexem só no `README.md`, com +6/−5 linhas:

- `73682b9`: a frase do topo agora diz "O RODAR é uma plataforma com um agente de voz com IA que conecta motorista, recebedor e a central de operações da transportadora (CCO), para que o caminhão não fique parado de graça". É a frase de apresentação da submissão, e ela fala de caminhão parado, que é o enquadramento certo para X10.
- `6c355dd`: o `rodar-keycloak` entra como quarto repositório, rotulado "auxiliar, protótipo pendente". Ele aparece na tabela de *Comece por aqui*, na linha do Login, em *Repositórios* e no rodapé. O total de testes do projeto passa de 837 para 839 (515 no backend, 184 no web e 140 no mobile). A contagem do web não mudou.
- O comentário do vídeo continua em `README.md:46` (`<!-- Vídeo de apresentação (YouTube): incluir a linha aqui. -->`). **Continua sem link.**

O código, os testes e a CI não mudaram. Não rodei de novo a suíte, que deu 184/184 em `4d9ea6f`, porque o diff é só de Markdown.

**Conferido agora, de fora (18:53):**

- `curl` em `/home`, `/dashboard`, `/dashboard/mobile-demo` e `/mobile-web` deu 200 nos quatro. Como é SPA, isso prova que o site está no ar, não que as telas renderizam.
- O link novo `github.com/rodarglobal/rodar-keycloak` dá 200, então o repo é público.
- O `/health` do backend responde `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado` e `demo_ligacao` true, no sha `6c01e0f`. Isso mostra configuração, não saldo de crédito de voz.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 2 RISCOS.**

- X1, X3 e X4: OK. A licença existe, o repo é público, não é fork, foi criado em 2026-11-22T04:25:12Z e o primeiro commit é de 22/11/2026 04:22.
- S4/S5: o script marca OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros. **Para S5, é falso positivo** (ver *Alertas*).
- X6: nenhum `.env` nem credencial. O RISCO vem de possível CPF ou telefone em `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São placeholders E.164 (`+5511999999999`) em mensagens de validação, ou seja, fictícios.
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 5h06m.

## Alertas

- **RISCO S5/X7: faltam 5h06m e o vídeo de 3 min ainda não tem link.** O OK do check-rules vem do comentário HTML em `README.md:46` e dos `tour.mp4` de 1 min, e nenhum dos dois é o vídeo da submissão. Este README é a porta de entrada declarada, então é aqui que o link precisa estar antes das 23h59.
- **A voz continua sendo o primeiro clique recomendado, e o saldo não está confirmado.** *Comece por aqui* manda o jurado para `/dashboard/mobile-demo` com "Começar com voz" e promete uma ligação "de verdade". O `STATUS.md` (`9e47bef`) registra os dois provedores de voz sem crédito, e não há registro de que alguém recarregou. Se a voz estiver indisponível na avaliação, o jurado vê o aviso `rodar.voz_indisponivel` logo na entrada: **H1 8→7**.
- **Componente que não funciona na tabela de entrada.** A linha do `rodar-keycloak` está declarada com honestidade ("não testado em produção, roda só localmente, não ligado à demo"), e isso está certo para a regra de declarar. Mas ela ocupa uma das quatro linhas da primeira tabela que o jurado lê, e um jurado de produto lê "protótipo pendente" como algo incompleto. Isso não muda a nota deste repo, porque nada no código do web depende do Keycloak.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` está com o commit verificado `75fd987` e não registra `6c355dd`/`17c8489` (Keycloak e 839 testes). As linhas que dizem "a demo publicada roda no modo Demo" e que tratam a voz real na URL pública como "não reconferido" continuam lá. Quem corrige é o time, com `/registrar rodar-web` em `rodar-ideas`, que não está congelado.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | O comportamento não mudou desde `5a27acd`/`4d9ea6f`: entrada sem login, R$ 525 de estadia no primeiro segundo, OCOREN com erros tratados, aviso quando falta voz e as quatro URLs públicas com 200 às 18:53. Não sobe para 9 porque o vídeo de 3 min não existe, porque não há registro de tours completos com ligação real na URL pública e porque o saldo de voz não está confirmado. |
| H2 | Implementação técnica | 8 | Nada mudou no código. A CI roda lint, typecheck, 184 testes, build e e2e com Playwright. `features/edi` está bem isolado, e LiveKit, SSE, Google Routes e EDI são integrações não triviais e bem usadas. Não chega a 9 porque `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o contrato OCOREN não tem teste contra o backend real e `fieldReportStay`/`HomeField` não têm teste. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. A frase nova do topo ("para que o caminhão não fique parado de graça") é boa para o enquadramento, mas impacto se mede no produto inteiro. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O que conta é o vídeo, que ainda falta. |
| | **Total do repo** | **16/20** | Igual ao anterior. Os commits são só de documentação. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Criado em 22/11/2026, primeiro commit em 22/11/2026 04:22 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | `README.md:407` diz que o projeto começou como AvisAI em 21–22/11/2026, depois da abertura, com o histórico todo no repo. O texto não diz onde o projeto começou |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados são placeholders E.164. O README declara que o número do visitante só é usado para discar e fica mascarado no backend. Não verifiquei isso aqui, porque é do backend |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | "O que é simulado", login simulado na tabela e o Keycloak como protótipo não ligado à demo |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e o SIP/Twilio do backend |
| S4 | Link de demo HTTPS no README | OK | 5 links. Os 4 da Vercel deram 200, e o backend `/health` está ok |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente. `README.md:46` é um comentário HTML. O OK do script é falso positivo |

## Maior retorno

1. **Gravar o vídeo de até 3 min sobre a produção atual, publicar no YouTube sem login e trocar o comentário `README.md:46` por uma linha com o link. Esse deve ser o último push deste repo, antes das 23h59.** Abram com a frase nova do topo, entrem por `/dashboard/mobile-demo`, mostrem o aviso ao recebedor e terminem nos R$ 525 e no OCOREN. Se a voz estiver sem crédito, gravem o tour em **Só texto** com o 1 min de voz que já foi gravado antes, em vez de deixar sem vídeo. Isso fecha S5/X7. **H1 8→9 = +1**, e é o maior peso no H4 do projeto.
2. **Confirmar hoje o saldo de voz e telefonia e fazer um tour completo com "Começar com voz" na URL pública.** Se não der para garantir o crédito até 12/12, troquem na mesma edição do item 1 a recomendação de *Comece por aqui* para começar por **Só texto**, que funciona sem crédito, e deixem a voz como opção. Isso **evita H1 8→7 (−1)**.
3. **Na mesma edição, tirar a linha do `rodar-keycloak` da primeira tabela de *Comece por aqui* e deixá-la só em *Repositórios* e no rodapé.** A declaração continua lá, e o jurado não abre a submissão lendo "protótipo pendente". Isso não muda pontos no repo, mas **protege H1 e H4 do projeto (evita −1 por percepção de incompleto)**. Testar o OCOREN no modo LIVE fica depois disso, se sobrar tempo.

## Observações

- A frase nova do topo é a melhor versão até agora para um júri de produto, dados e economia: diz quem, o quê e por que importa ("parado de graça") sem jargão de logística.
- Declarar o Keycloak é correto para a regra de declarar componentes. Quem confere a origem dele (X1/X2) é o judge do projeto, porque o repo não é este.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). A demo e o backend precisam ficar no ar durante a avaliação. Não mexam nas variáveis da Vercel nem no ECS sem necessidade, e acompanhem o saldo dos provedores de voz, porque é o único ponto que pode quebrar sem commit.
