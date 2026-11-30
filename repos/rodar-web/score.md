# Judge: rodar-web, 2026-11-30 09:37

Gatilho: push na main de rodar-web 5a27acd por lucaslco1. Commit avaliado: 5a27acd.

**Nota do repo: 16 / 20** (H1+H2)

Desde o score de `27b37b4` (16/20, 29/11 23:45) entraram 12 commits em dois merges (`9e47bef` e `5a27acd`). São 45 arquivos, com +1.188/−106 linhas:

- **Entrada sem login de verdade** (`6f1fa81`, `src/app/router.tsx`). Sem sessão, `RequireSession` agora manda para `DEMO_ENTRY` em vez de `/login` e volta ao endereço pedido. O `/login` só aparece para quem saiu pelo botão (`signedOut`). Isso **resolve o alerta herdado** do link "Demo do app mobile" do menu (`HomeNav.tsx:36` → `/dashboard/mobile-demo`), que antes caía no login. Também acaba com o "recarregar devolve ao login". Há um e2e novo que cobre os dois casos.
- **Cena de abertura** (`cad5a0f`, `OPENING_SCENE` em `src/lib/config.ts`). O painel abre com uma carreta de 30 t parada há 11h20 no CD, acima da franquia, e mostra R$ 525 de estadia no primeiro segundo. Para o vídeo e para um jurado que abre a demo por 30 s, é a mudança de maior efeito do ciclo. O smoke e2e confere a frase da franquia e o valor.
- **OCOREN na página da viagem** (`60dc035`, `37c4e91`, `5f9b58a`). `src/features/edi/` tem prévia e download do arquivo EDI. Na Demo ele é gerado no navegador no layout 5.0. No modo API vem de `GET /rotas/:id/ocoren` e `GET /edi/parceiros`, decodificado byte a byte para manter as posições do layout em cp1252, com guarda de tipo de resposta e erros mapeados (409, 401/403, 404/405). São 9 testes novos em `tests/edi.test.mjs`. É a primeira integração que conversa com o "conector entre sistemas" da trilha e com o que o ADR-0001 diz que vendemos.
- **Aviso de voz sem crédito** (`45570d7`). O agente publica `rodar.voz_indisponivel` e a Demo avisa, em vez de ficar muda. É falha tratada, que conta em H1.
- **Ligação real com canal próprio** (`036e843`). Quem pediu a ligação vê só a própria transcrição, por uma `chave` opcional no contrato de `/demo/ligar`.
- **Textos.** O cartão "Em campo" agora separa o relato da leitura do time ("A causa apontada: falta de aviso."). Isso fecha o exagero apontado no ciclo anterior. Os botões dos planos abrem a parte da Demo que descrevem, o contato admite que não envia nada e o rodapé fala de Hack Brasil 2026.

**Rodado neste ciclo, no checkout da CI** (`npm ci` e depois removido): `typecheck` OK, `lint` OK (182 arquivos, nenhum aviso), `npm test` **184/184**, `build` OK (só o aviso de chunk grande de sempre). O README diz 184, e bate. Não rodei o e2e do Playwright, porque não há navegador no runner. `curl` em `/home`, `/demo`, `/dashboard/mobile-demo` e `/mobile-web` da URL pública deu 200 em todos. Como é SPA, isso prova que o site está no ar, não que cada tela renderiza.

Saída de `sh scripts/check-rules.sh ../rodar-web`: **0 FALHA e 3 RISCOS**.

- X1, X3 (licença presente) e X4 (público, não é fork, criado em 22/11/2026 04:25Z): OK.
- S4/S5: README com execução, dependências, demo HTTPS, simulado e terceiros declarados. **RISCO:** falta o link do vídeo de até 3 min.
- X6: nenhum `.env` nem credencial. **RISCO** de possíveis CPF ou telefone em `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São placeholders (`+5511999999999` em mensagens de validação E.164).
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 14h22m para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo), com 14h de prazo:** `README.md:39` continua sendo o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. É o único entregável que falta neste repo, e ele vale para o projeto inteiro (S5/X7). Os `tour.mp4` de 1 min não substituem o vídeo.
- **Tudo o que o vídeo mostra mudou nesta madrugada.** Mudaram a cena de abertura, a entrada sem login, os cartões da home e o OCOREN. Grave o vídeo **sobre `5a27acd` já publicado na Vercel**. Depois de gravar, não mexa mais em `/home`, `/demo`, `/dashboard` nem `MobileWebDemoPage`. Um push depois da gravação faz o vídeo mostrar outro produto, e o último push precisa ser antes das 23h59.
- **OCOREN no modo API não foi conferido por mim contra o backend.** O contrato (`/edi/parceiros`, `/rotas/:id/ocoren`, `text/plain` em cp1252) está testado só do lado do cliente. Se o vídeo mostrar o download no modo API, faça isso antes com o backend publicado. Na Demo o arquivo é local e está declarado no README.
- **Tour com ligação real na URL pública:** continua sem registro de várias rodadas depois de `036e843`, que mudou o canal da transcrição. O `decisoes`/STATUS registra 3 ligações reais só em `3c494bb`, e o resumo falado depois da ligação "não foi reconferido".
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` ainda tem como commit verificado `033c898`. Ele dá o link do menu como "Não commitado" e diz 146 testes na linha de Qualidade (hoje são 184). Não cita `27b37b4`, a cena de abertura, o OCOREN, a entrada sem login nem o aviso de voz sem crédito. Nada marcado como **Ok** falta no código. Quem corrige é o time, com `/registrar rodar-web` (e nesse caso é commit em `rodar-ideas`, não em código).

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Os três pontos fracos do ciclo anterior que eram de código foram fechados: nenhum link da home cai mais no login, recarregar não derruba a sessão e a estadia aparece em R$ 525 assim que o painel abre (`OPENING_SCENE`, confirmado no smoke e2e). Falha de voz sem crédito agora é avisada, e o OCOREN trata 409, 401/403 e 404/405 com mensagem própria. Não sobe a 9 porque não vi o vídeo de 3 min e porque não há prova de várias rodadas do tour com ligação real na URL pública depois de `036e843`. Nota 9 exige essa prova. |
| H2 | Implementação técnica | 8 | `features/edi` é um módulo limpo: modelo puro de 257 linhas com 9 testes, cliente com guarda de tipo e leitura byte a byte para respeitar o layout de posições fixas, e um comentário que explica por que o download não pode partir de prévia automática (avança a sequência no backend). O roteamento com `signedOut` é simples e tem e2e. A CI roda lint, typecheck, 184 testes, build e e2e, e LiveKit, SSE, Google Routes e agora EDI são integrações não triviais bem usadas. Não chega a 9 por três motivos: `MobileWebDemoPage.tsx` continua com 1.237 linhas, o contrato OCOREN não tem teste contra o backend real e `fieldReportStay` e `HomeField` seguem sem teste. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. A cena de abertura e o OCOREN ("prova da espera para o embarcador") deixam o impacto visível, mas isso conta no projeto. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **16/20** | Igual ao anterior (`27b37b4`), mas com menos risco de cair: os motivos de H1 7 foram removidos |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 04:22 |
| X2 | Nenhum código privado anterior ao evento | OK | O README e agora o rodapé declaram a origem no UNMUTE by Agora (novembro de 2026), nos mesmos repos |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados do script são placeholders E.164. O OCOREN da Demo usa transportadora, embarcador e NF fictícios. O celular removido em `0ef62bf` segue no histórico do git, fora da demo |
| — | Segredo no git | OK | Só o `.env.example`. Credenciais de voz e telefonia ficam no backend, nunca em `VITE_*` |
| — | Mocks declarados no README | OK | "O que é simulado" agora cobre a entrada sem login, a cena de abertura, o OCOREN local e o formulário de contato que não envia |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e o SIP/Twilio do backend |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home`, `/demo` e `/mobile-web` (200 agora) |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente (linha 39) |

## Maior retorno

1. **Gravar o vídeo de até 3 min sobre `5a27acd` em produção e pôr o link na linha 39 do README, antes das 23h59.** Abra com o caminhão parado na doca, em uma frase para quem não é de logística. Entre por `/demo`: a cena de abertura já mostra os R$ 525. Mostre o aviso ao recebedor por voz e termine no OCOREN como prova para o embarcador. Isso fecha o RISCO S5. **H1 8→9 = +1**, e é o que mais pesa no H4 do projeto.
2. **Fazer 3 tours completos com ligação real na URL pública depois de `036e843` e registrar com `/registrar rodar-web`.** Se algum falhar, corrija antes de gravar. Sem essa prova, um jurado que tenta a ligação e não ouve nada derruba **H1 8→7 (−1)**. Com ela e o vídeo, o 9 fica defensável.
3. **Testar o download do OCOREN no modo API contra o backend publicado, ou não mostrar o modo API no vídeo.** Se o contrato divergir, o cartão mostra erro na frente do júri: **evita H2 8→7 (−1)** e protege o argumento de integração do H3 do projeto.

## Observações

- O mês inteiro de trabalho visível está concentrado nas últimas 36 horas antes do prazo. Isso não infringe regra nenhuma, mas a CI verde e os 184 testes são o que impede um jurado técnico de ler pressa no histórico.
- A partir de 01/12 e até 12/12, nenhum commit neste repo (X8). A demo na Vercel precisa ficar no ar durante a avaliação: não mude variáveis de ambiente nem o projeto da Vercel nesse período sem necessidade, porque um redeploy com `VITE_API_BASE_URL` errado derruba o modo API.
- O aviso "voz sem crédito" é honesto, mas no vídeo ou na avaliação ele é um produto sem voz. Confira o saldo do serviço de voz e do SIP para cobrir o período de avaliação.
