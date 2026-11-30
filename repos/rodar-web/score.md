# Judge: rodar-web, 2026-11-30 10:21

Gatilho: push na main de rodar-web 4d9ea6f por lucaslco1. Commit avaliado: 4d9ea6f.

**Nota do repo: 16 / 20** (H1+H2)

Desde o score de `5a27acd` (16/20, 30/11 09:37) entrou um commit de texto (`658b74a`), trazido pelo merge `4d9ea6f`. São 3 arquivos, com +4/−4 linhas:

- O rodapé da home (`src/assets/locales/home.ts`, `footer.about` em pt-BR e en), a landing estática em `docs/RODAR-telas/landing-page/01-landing/index.html` e o *Histórico* do `README.md:386` **deixam de citar o hackathon UNMUTE by Agora**. O README continua dizendo que o projeto "começou como *AvisAI*, em 21–22/11/2026" e que todo o histórico está nos repositórios.
- Nenhuma mudança de comportamento, de teste ou de CI. Nenhum teste dependia do texto removido.

**Rodado neste ciclo, no checkout da CI** (`npm ci`, depois removido): `typecheck` OK, `lint` OK, `npm test` **184/184**. Não rodei build nem e2e, porque a mudança é só de texto e não há navegador no runner. `curl` em `/home` e `/demo` da URL pública deu 200 nos dois. Como é SPA, isso prova que o site está no ar, não que as telas renderizam.

Saída de `sh scripts/check-rules.sh ../rodar-web`: **0 FALHA e 3 RISCOS**.

- X1, X3 (licença presente) e X4 (público, não é fork, primeiro commit em 22/11/2026): OK.
- S4/S5: README com execução, dependências, demo HTTPS, simulado e terceiros declarados. **RISCO:** falta o link do vídeo de até 3 min.
- X6: nenhum `.env` nem credencial. **RISCO** de possíveis CPF ou telefone em `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São placeholders (`+5511999999999` em mensagens de validação E.164).
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 13h38m para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo), com 13h38m de prazo:** `README.md:39` continua sendo o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. É o único entregável deste repo que falta, e ele vale para o projeto inteiro (S5/X7). Os `tour.mp4` de 1 min não substituem o vídeo.
- **Voz sem crédito nos dois provedores** (registrado em `repos/rodar-web/STATUS.md`). O painel avisa com `rodar.voz_indisponivel`, mas um jurado que clicar em "ligar" na demo vê um produto de voz sem voz. Isso é do backend e da conta, não deste repo, só que aparece aqui. Se não houver saldo durante a avaliação, H1 do repo cai de 8 para 7.
- **Commit de texto durante a janela do vídeo.** O alerta anterior pedia para não mexer mais em `/home` depois de gravar. Este commit mudou o rodapé da `/home`. Se o vídeo já foi gravado, a diferença é pequena e não importa. Se ainda não foi, grave sobre `4d9ea6f` e pare aqui.
- **A origem saiu do rodapé e do README** (ver *Observações*). Não é FALHA de X1 nem de X2 pelas regras escritas: 21–22/11 é depois da abertura de 04/11, e o histórico está todo no repo. Mas a declaração de origem que eu tinha contado a favor no X2 ficou mais vaga.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:122` marca como **Ok** "Rodapé ... Começou como AvisAI no hackathon UNMUTE by Agora", e a linha 4 diz que o rodapé "mantém a origem no UNMUTE by Agora". Isso não existe mais no código desde `658b74a`. O commit verificado ainda é `5a27acd`. Quem corrige é o time, com `/registrar rodar-web`, e o commit é em `rodar-ideas`, não em código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Nada mudou no comportamento desde `5a27acd`. A entrada sem login leva qualquer endereço para a Demo, a cena de abertura mostra R$ 525 de estadia no primeiro segundo e o OCOREN trata 409, 401/403 e 404/405. A falta de crédito de voz é avisada na tela. A demo responde 200 na URL pública. Não sobe para 9 porque não vi o vídeo de 3 min, porque não há registro de várias rodadas do tour com ligação real depois de `036e843` e porque a voz está sem crédito agora. |
| H2 | Implementação técnica | 8 | Continua igual: `features/edi` limpo e testado, roteamento com `signedOut` coberto por e2e, CI com lint, typecheck, 184 testes, build e e2e, e LiveKit, SSE, Google Routes e EDI bem usados. Neste ciclo, typecheck, lint e testes passaram de novo. Não chega a 9 porque `MobileWebDemoPage.tsx` tem 1.237 linhas, o contrato OCOREN não tem teste contra o backend real e `fieldReportStay`/`HomeField` não têm teste. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **16/20** | Igual ao anterior (`5a27acd`). O commit é só de texto. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O código de 21–22/11 é posterior à abertura. O README ainda diz que o projeto começou como AvisAI em 21–22/11, mas não diz mais onde. Ver *Observações* |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados do script são placeholders E.164. O celular removido em `0ef62bf` continua no histórico do git, fora da demo |
| — | Segredo no git | OK | Só o `.env.example`. Credenciais de voz e telefonia ficam no backend |
| — | Mocks declarados no README | OK | "O que é simulado" cobre a entrada sem login, a cena de abertura, o OCOREN local e o contato que não envia |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e o SIP/Twilio do backend |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home` e `/demo` (200 agora) |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente (linha 39) |

## Maior retorno

1. **Gravar o vídeo de até 3 min sobre `4d9ea6f` em produção e pôr o link na linha 39 do README antes das 23h59. Esse precisa ser o último push deste repo.** Abra com o caminhão parado na doca, explicado em uma frase para quem não é de logística. Entre por `/demo`, onde os R$ 525 já aparecem, mostre o aviso por voz ao recebedor e termine no OCOREN como prova para o embarcador. Isso fecha o RISCO S5. **H1 8→9 = +1**, e é o que mais pesa no H4 do projeto.
2. **Pôr crédito na voz e fazer 3 tours completos com ligação real na URL pública, registrando com `/registrar rodar-web`.** Sem isso, um jurado que tenta a ligação recebe o aviso de voz indisponível: **evita H1 8→7 (−1)**. Com isso e o vídeo, o 9 fica defensável.
3. **Testar o download do OCOREN no modo API contra o backend publicado, ou não mostrar o modo API no vídeo.** Se o contrato divergir, o cartão mostra erro na frente do júri: **evita H2 8→7 (−1)** e protege o argumento de integração do H3 do projeto.

## Observações

- **Origem do projeto.** As regras escritas não proíbem levar a outro hackathon um projeto começado depois de 04/11, desde que o histórico esteja no repo. Apagar o nome do evento de origem não muda nenhuma nota. Mas, se um jurado encontrar o AvisAI no UNMUTE by Agora, uma declaração que foi removida na véspera do prazo parece ocultação, e uma declaração mantida mostra transparência. Se a remoção foi para não confundir quem lê, considerem deixar a origem pelo menos no README (sem commit depois de 01/12). Se houver dúvida, perguntem em oi@hackbrasil.com. Confiram também se os READMEs de `rodar-backend` e `rodar-mobile` dizem a mesma coisa que este, porque versões diferentes nos três repos chamam mais atenção.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). A demo na Vercel precisa ficar no ar durante a avaliação: não mexam em variáveis de ambiente nem no projeto da Vercel sem necessidade, porque um redeploy com `VITE_API_BASE_URL` errado derruba o modo API.
- O trabalho visível continua concentrado nas últimas 36 horas antes do prazo. A CI verde e os 184 testes são o que impede um jurado técnico de ler pressa no histórico.
