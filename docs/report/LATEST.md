# Judge: RODAR (projeto), 2026-11-28 13:58

Gatilho: push na main de rodar-backend a68df4e por HenryFacens.
Repositórios avaliados: rodar-backend a68df4e, rodar-web e2095ad, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 agravado por `/demo/ligar`) · Prazo: faltam 2d10h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-1312](judge-20261128-1312.md), 24/40): a nota **fica em 24**. Entraram 3 commits, todos às 13h35, que formam uma única feature: "o visitante faz o papel do recebedor e recebe a ligação do agente no próprio celular". A ideia ataca o maior buraco de H1 ("o recebedor nunca atende"). Mas o backend ainda não está no ar, e o web já está, então a demo pública **piorou** neste momento. O risco de X6 também ficou concreto.
- **backend `a68df4e`:** operador por SIP com o agente falando, `POST/DELETE /demo/sessao` e `POST /demo/ligar`, com 10 testes novos. O `repos/rodar-backend/score.md` foi refeito às 13h55 no mesmo commit e dá **16/20** (-1, H2 9→8 por desenho de abuso). Aceito: conferi `api/demo.py:43-45` (`_ip` usa o **primeiro** valor de `X-Forwarded-For`, que o cliente controla) e `conversa.py:125` (grava `FALA_RECEBEDOR` em leitura aberta).
- **web `e2095ad`:** o cartão "Receba a ligação do agente" (`RealCallCard`), a ponte `demoBridge.ts` (o que o agente faz de verdade muda a tela do celular simulado) e o `ReceiverCallPhone` em modo `live`, com selo "Ligação real". O `score.md` do web é de `70a2414`, 6 commits atrás, e conferi eu mesmo: `typecheck` sem erros e **152/152 testes** (eram 146). A nota cai para **14/20** (H1 8→7), porque o commit já está na Vercel e quebra a voz ao vivo da demo pública (ver *Alertas*). Volta a 15 assim que o backend estiver no ar.
- **mobile `97a5802`:** só o total de testes no README (745). Mantém **14/20**.

**Conferido às 13h59 (-03):**
- O `/health` do CloudFront responde `ok` (banco, LLM, LiveKit, Twilio e auth), com **`sha: "66e13fb"`**. `a68df4e` foi enviado às 13h35 e ainda não chegou.
- `POST /demo/ligar` e `POST /demo/sessao` devolvem **404**.
- Vercel: `/home`, `/mobile-web`, `/dashboard/operator` e `/dashboard/mobile-demo` respondem 200. O bundle publicado (`operations-*.js`) **já tem** `/demo/ligar` e aponta para o CloudFront, ou seja, `e2095ad` já está em produção.
- Seguem `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`. No fluxo do produto, fora do cartão da Demo, a ligação ao recebedor continua terminando `nao_atendida`.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe.** Nenhum dos READMEs tem o link (os comentários-lembrete continuam no backend l.44, web l.39 e mobile l.38). Sem o vídeo, o projeto é desclassificado. Faltam 2d10h.
- **RISCO X6, agravado: assim que `a68df4e` entrar no ar, a demo pública liga para qualquer celular brasileiro e publica o que a pessoa disser.**
  - O login não é barreira, porque `/auth/sso` não tem senha. O `aceite` é um booleano mandado pelo cliente.
  - O limite por IP é contornável: `_ip()` usa o primeiro valor de `X-Forwarded-For`. Restam só 1 ligação por número a cada 10 min e o teto global de 20 por dia.
  - A fala de quem atende é gravada como `FALA_RECEBEDOR` na rota 2, e `/eventos`, `/cco/estado` e `/cco/stream` são leituras abertas. O próprio web depende disso: o `demoBridge` lê `fala_recebedor` do stream público para preencher o celular do recebedor.
  - Isso é dado pessoal real de terceiro exposto na demo, o caso do item 6.9. Também é uma reclamação garantida: 12 dias de avaliação com um robô ligando para números desconhecidos.
  - Somado ao Twilio PSTN já ligado no 3º nível (alerta da rodada anterior, ainda sem confirmação do destino).
- **H1, agora: a voz ao vivo da demo pública está quebrada.** O web `e2095ad` trocou `createLiveKitToken` por `POST /demo/sessao` sem fallback, e o backend no ar ainda é `66e13fb` (404). O botão "Testar ao vivo (LiveKit)" falha, e o cartão "Receba a ligação" termina em erro genérico ("failed", porque o 404 não está mapeado). É o segundo descompasso de contrato web↔backend no mesmo dia (o primeiro foi o operador, `e284908`). Confiram o deploy do backend antes de qualquer outra coisa.
- **H1 na avaliação: qualquer pessoa pode derrubar a Demo do júri.** O teto diário de `/demo/ligar` é global e em memória, e cada `POST /demo/sessao` faz `rotas.reset` na rota 2. Dois jurados ao mesmo tempo, ou um curioso, zeram a sessão um do outro.
- **H1: o recebedor do fluxo do produto continua não atendendo.** O cartão da Demo é um caminho paralelo, disparado à mão. A chegada simulada do caminhão continua ligando em modo `rtc` para uma sala que ninguém abre. E `ligacoes.ligar` registra "Recebedor avisado" logo depois de discar, mesmo sem ninguém atender.
- **Sem mudança:**
  - os dois escalonamentos paralelos (`tasks.loop_escalonamento` e `chamados.monitorar`);
  - a falta de fallback no fim de `acompanhar_twilio`;
  - a negação em `_FILA_NA_DOCA` e no ramo `complemento`;
  - a 5e em 3/4;
  - o e2e de voz real feito só contra o backend local;
  - `.idea/` e `.pyc` versionados no mobile;
  - nenhum teste de contrato web↔backend com respostas reais.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` para em `73f69bd` (não cita `66e13fb` nem `a68df4e`), e o `repos/rodar-web/STATUS.md` para em `4a8e976` (não cita `e284908` nem `e2095ad`). O do mobile está em `7cc5f45`, em dia, a não ser pelo commit de README. Rodem `/registrar` no backend e no web.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | a68df4e | 8 | 8 | **16** | `repos/rodar-backend/score.md` (13h55, mesmo commit). Cai 1 em H2: a endpoint que liga para terceiros confia num cabeçalho do cliente, tem limitador em memória e deixa a transcrição em leitura aberta |
| rodar-web | e2095ad | 7 | 7 | **14** | Conferido pelo judge projeto (o `score.md` é de `70a2414`). 152/152 testes e `typecheck` limpo. A ponte `demoBridge` é pura e testada. Cai 1 em H1 porque, em produção, a voz ao vivo agora depende de uma rota que não existe no backend no ar. Volta a 15 com o deploy |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Só README desde `7cc5f45`. Mantém |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém, com viés de baixa. Os links abrem: Vercel 200 e CloudFront com banco, LLM e auth. A voz real tem prova em aparelho (20/20, estadia de R$ 405,00 vinda do backend). Se `a68df4e` entrar no ar com o trunk SIP, "o júri recebe a ligação do recebedor" é a prova mais forte que o produto já teve. Mas às 13h59 ela é promessa (404), a voz ao vivo do web está quebrada pelo descompasso de deploy, o recebedor do fluxo do produto continua `nao_atendida` e o vídeo não existe. Cai para 6 se o backend não entrar no ar até a gravação |
| H2 | Implementação técnica | 7 | Mantém. Há pontos fortes: a cascata SIP → PSTN → RTC com fallback por tempo, a máscara do número, o teto de 180 s por ligação, o `demoBridge` puro e testado e os guards de shape no `ApiClient`. Não sobe porque uma endpoint pública que gasta dinheiro e liga para terceiros tem limites contornáveis, a transcrição de quem atende fica aberta, o contrato web↔backend quebrou de novo sem teste que pegasse (o web publicou antes do backend e não tem fallback) e seguem os dois escalonamentos paralelos |
| H3 | Impacto | 7 | Mantém. A dor tem fonte brasileira: IER 2025 (5h09 de espera média, 11h40 em CD na Grande SP) e CNTA 2025 (91% não recebem a estadia). O benefício está estimado em R$ por entrega, e o OCOREN liga o produto ao TMS. A ligação ao celular do jurado torna "avisamos o recebedor" tangível para quem nunca viu uma doca. Sem piloto ou usuário real, não passa de 7 |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Com a doca explicada do zero, a voz real no celular, a ligação real ao "recebedor" e o fechamento com o valor em R$, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **mas só se o vídeo existir** (X7). Com o vídeo, o backend no ar e a ligação blindada, a nota provável é 28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada no README do mobile |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | O script confirmou nesta rodada. Manter públicos até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO** na demo | Os literais apontados pelo script são fictícios (`+55199000000xx`, `+5511900000001` com `carlos@rotasul.test`, o exemplo "(11) 91234-5678", `+5511999999999` como exemplo E.164 no web, SVG no keycloak). O risco real é de comportamento: `/demo/ligar` liga para números digitados por qualquer um e expõe a fala de quem atende em leitura aberta. Hoje está em 404; vira problema no próximo deploy. Some-se o PSTN Twilio do 3º nível, com destino não confirmado. `test_demo.py` usa `(31) 99157-0000`: nunca é discado, mas troquem pelo padrão `9000000xx` |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy. A Demo só pode ser ligada ou desligada pela configuração do ambiente (por exemplo, trunk vazio → 503) |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4 pessoas. Confirmar no painel |
| X10 | Enquadramento | OK | Doca, estadia e fluxo de informação entre motorista, recebedor e CCO. O "modo direção" não pode ser vendido como segurança do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**.
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- X6 por telefones no backend (`.env.example:43`, `settings.py:36`, `seed.py:36` e `:105`, `demo.py:94`), no web (mockup `04-trip-dispatch-cadastro`, `dispatch.ts`) e no keycloak (`rodar-logo.svg`). São 3 falsos positivos.
- O keycloak não tem seção de dependências, link da demo HTTPS nem a separação do que é de terceiros (3).
- Deram OK: X1, X3 e X4 nos quatro, a main em dia com o remote, e o README completo em backend, web e mobile.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Recomendação: submeter backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK, com ressalva.** Vercel e CloudFront estão no ar, mas a voz ao vivo e o cartão de ligação real do web falham até o backend `a68df4e` chegar. No painel, usem `rodar-web-beta.vercel.app/home`. Mantenham no ar até o fim da avaliação |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

1. **Gravar o vídeo de 3 min e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Comecem pela doca em uma frase, para um júri que nunca viu um caminhão parado.
   - Mostrem a voz real no celular contra o CloudFront, já no `sha` final.
   - Mostrem a ligação real ao "recebedor": o celular de alguém do time toca, o agente pergunta doca e horário, e a resposta aparece no painel.
   - Mostrem o escalonamento e o operador em `/dashboard/operator`.
   - Fechem com a estadia em R$ e o OCOREN.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **Blindar `/demo/ligar` e `/demo/sessao` antes de colocá-los no ar, em 28 ou 29/11, com testes.** Se não couber, deixem o trunk vazio em produção (503) e mostrem a ligação só no vídeo.
   - Tirem o IP de `CloudFront-Viewer-Address` ou do **último** valor de `X-Forwarded-For`.
   - Não persistam `FALA_RECEBEDOR` em leitura aberta na Demo. Se o web precisa mostrar a conversa ao vivo, devolvam no `/demo/ligar` um token de leitura válido só para aquela ligação.
   - Troquem o teto diário global por um teto por hora, guardado no Postgres, e não reiniciem a rota 2 se já houver uma sessão ativa nela.
   - Mapeiem o 404/503 no `RealCallCard` e deem ao `liveVoice` um fallback para `createLiveKitToken`, para o web nunca mais depender da ordem dos deploys.
   - Retorno: **X6 RISCO→OK; H2 7→8 = +1.** Também protege H1 durante os 12 dias de avaliação.
3. **Pôr o backend no ar e provar a ligação contra a AWS, em 29/11.**
   - Confiram que o `/health` mostra `a68df4e` (ou a HEAD) e exponham `sip_configurado`.
   - Façam uma ligação real para o celular de alguém do time, com o painel mostrando doca e horário, e registrem em `evidence/` com o `sha`.
   - Na mesma passada, deixem a chegada do fluxo do produto usar a mesma perna SIP para um número do time (e não `nao_atendida` em modo `rtc`), e só registrem "Recebedor avisado" quando alguém atender.
   - Retorno: **H1 7→8 = +1**, e dá ao vídeo o momento mais forte do produto.

## Observações

- A direção é a certa: transformar "avisamos o recebedor" em "o seu celular vai tocar agora" é exatamente o que um júri de produto e growth lembra. O problema é publicar uma ferramenta que liga para desconhecidos com a confiança de uma ferramenta interna, e publicar o front antes do back.
- O padrão "web e backend no mesmo minuto, deploys de duração diferente" já quebrou a demo duas vezes hoje. Na reta final, façam o deploy do backend primeiro, confiram o `/health` e só depois façam push do web.
- Custo: 20 ligações de até 180 s por dia dão cerca de 60 min de SIP e PSTN, mais os minutos do agente. É pouco, mas o limitador em memória zera a cada deploy e se multiplica pelo `desired_count` do ECS.
- `PLAN.md` segue sem *Demo path* concreto. O roteiro do vídeo precisa existir antes de gravar.
- Pendências do time, fora da nota: `/registrar` no backend e no web, e o `/adr` da troca Agora → LiveKit (o `CLAUDE.md` ainda cita a Agora como stack de voz).
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8).
