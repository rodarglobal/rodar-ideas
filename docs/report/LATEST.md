# Judge: RODAR (projeto), 2026-11-28 20:57

Gatilho: push na main de rodar-web 7421afa por lucaslco1.
Repositórios avaliados: rodar-backend bd28856, rodar-web 7421afa, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 2d3h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-1727](judge-20261128-1727.md), 24/40): a nota **fica em 24**. Pela primeira vez no dia, backend e web estão no ar no `sha` da HEAD, e a home conta a dor em uma frase. Nenhum dos três bloqueios do relatório anterior foi resolvido: o vídeo ainda não existe, a Demo não foi blindada e não há prova de ligação real contra a AWS.
- **web `7421afa`** (merge de `82cb314` e `50a24b8`): a primeira tela da home diz "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." e mostra um registro de viagem fictício. `/` e as rotas desconhecidas abrem a home, e `/demo` entra direto, sem tela de login. O `repos/rodar-web/score.md` foi refeito às 20h55 sobre `7421afa` e dá **15/20** (160/160 testes, typecheck, lint e build). Aceito.
- **backend `bd28856`:** sem commit novo. O `score.md` é do mesmo commit e dá **16/20**. Aceito.
- **mobile `97a5802`:** sem commit novo. Mantém **14/20**, a estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, anterior à HEAD, e as diferenças são só de README.
- **keycloak `de1817a`:** sem commit desde 26/11. Mantém 10/20.

**Conferido às 20h58 (-03):**
- O `/health` do CloudFront responde `ok` (banco, LLM, LiveKit, Twilio e auth) com **`sha: "bd28856"`**, a HEAD do backend. O descompasso de deploy das 17h28 acabou.
- `POST /demo/tour`, `/demo/ligar` e `/demo/sessao` devolvem **401** sem token. As três rotas estão no ar, e o tour por voz não é mais 404.
- Na Vercel, `/`, `/home`, `/demo`, `/login`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/dashboard/operator` respondem 200. Os chunks publicados já têm a frase nova da home ("isso tem registro"), ou seja, `7421afa` está em produção.
- Seguem `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`. O `/health` ainda não informa se o trunk SIP está configurado.
- `_ip()` em `backend/app/api/demo.py:56-58` continua usando o **primeiro** valor de `X-Forwarded-For`.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe.** Nenhum dos quatro READMEs tem o link. Os comentários-lembrete continuam no backend (l.44), no web (l.39) e no mobile (l.38). Sem o vídeo, o projeto é desclassificado. Faltam 2d3h, e o produto já está estável o bastante para gravar hoje.
- **RISCO X6 alto, em produção, e agora mais fácil de alcançar.**
  - Com `50a24b8`, `/demo` entra sem tela de login, e `/auth/sso` dá token sem senha.
  - `/demo/ligar` liga para qualquer celular brasileiro digitado ou dito. O aceite é um booleano do cliente. O limite por IP usa o primeiro `X-Forwarded-For`, que quem chama controla, e o teto diário fica em memória.
  - A fala de quem atende vira `FALA_RECEBEDOR` em `/eventos`, `/cco/estado` e `/cco/stream`, que têm leitura aberta.
  - Ainda não há caso conhecido de dado de terceiro exposto, por isso é RISCO e não FALHA. Basta alguém digitar o número de outra pessoa para virar FALHA, durante 12 dias de avaliação sem poder fazer commit.
- **RISCO H1 na avaliação:** `/demo/tour` não tem teto global. Um script pode esgotar o crédito e a cota de agentes, e o jurado fica sem voz. Além disso, cada `POST /demo/sessao` reinicia a rota 2, então dois jurados ao mesmo tempo zeram a sessão um do outro. O canal `rodar.control` aceita texto livre de até 600 caracteres, e o agente fala esse texto "exatamente".
- **H1: o cartão "Receba a ligação do agente" pode não tocar na mão do júri.** O `STATUS.md` do web diz que, na AWS, a ligação dá "não disponível" (sem trunk SIP), mas o `/health` diz `twilio_configurado: true`. Ninguém registrou em `evidence/` uma ligação real contra a AWS. Ou provem a ligação, ou escondam o cartão quando o backend devolver 503.
- **H1: o recebedor do fluxo do produto continua não atendendo.** Fora dos cartões da Demo, a chegada liga em modo `rtc` para uma sala que ninguém abre (`nao_atendida`).
- **Declarações contraditórias que o júri lê:**
  - O README do web, na l.313, diz "sem áudio, SIP ou chamada telefônica", e as l.247-249 descrevem a ligação real. As l.184 e 281 ainda citam "Agora RTC", que saiu do código.
  - O README do backend, na l.36, diz que o app do motorista "não tem demo web própria", mas `/mobile-web` está no ar. A tabela de serviços externos do backend ainda diz "Gemini Live" e não cita o Twilio SIP nem `/demo/ligar` e `/demo/tour` como simulação ou terceiros.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para em `4ea4fe4`. Não cita `82cb314`, `50a24b8` nem `7421afa` e ainda fala em "146 testes", quando são 160. `repos/rodar-mobile/STATUS.md` para em `7cc5f45`, mas `97a5802` só muda o README. Rodem `/registrar rodar-web`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | bd28856 | 8 | 8 | **16** | `repos/rodar-backend/score.md` (17h25, mesmo commit). Agora está no ar na HEAD. Continuam o IP contornável, o limitador em memória e a falta de teto global |
| rodar-web | 7421afa | 8 | 7 | **15** | `repos/rodar-web/score.md` (20h55, mesmo commit). 160/160 testes, smoke e2e corrigido, home com a dor em uma frase. Continuam abertos o contrato de `/cco/estado`, o cache negativo da Routes API e o README contraditório |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto, sem commit novo. O `score.md` (13/20) é de `cd9f62e` |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém, mas está mais perto do 8. Os dois lados estão no ar na HEAD (`/health` em `bd28856`, home nova na Vercel), as oito rotas públicas abrem, e `/demo` entra sem login, que é o que um júri que não instala nada precisa. O tour por voz deixou de ser 404. A voz real tem prova em aparelho (estadia de R$ 405,00 vinda do backend). Não sobe por três motivos: nenhuma ligação real foi registrada contra a AWS, e o cartão de ligação pode mostrar "não disponível" ao jurado; qualquer visitante pode esgotar o agente ou reiniciar a rota 2 de outro; e o recebedor do fluxo do produto termina `nao_atendida`. O vídeo, que é o plano B do item 7.3, não existe |
| H2 | Implementação técnica | 7 | Mantém. Pontos fortes: a cascata SIP → PSTN → RTC, o despacho do agente por metadata no JWT, a troca limpa de Agora por LiveKit no web, `extractBrazilianMobile` e `demoBridge` testados, smoke e2e com três cenários e 160 + 438 + 140 testes com CI. Desta vez a ordem de deploy deu certo. Não sobe: endpoints públicas que gastam dinheiro e ligam para terceiros confiam num cabeçalho do cliente, guardam limite em memória e não têm teto global; a transcrição de quem atende fica em leitura aberta; o `rodar.control` aceita texto livre; e não há teste de contrato web↔backend com respostas reais |
| H3 | Impacto | 7 | Mantém. A dor tem fonte brasileira: IER 2025 (5h09 de espera média, 11h40 em CD na Grande SP) e CNTA 2025 (91% não recebem a estadia). O benefício está estimado em R$ por entrega, e o OCOREN liga o produto ao TMS. A home nova põe os 11h40 e a estadia calculada antes de qualquer clique, o melhor ganho do ciclo para um júri de dados, produto e growth. Sem piloto nem usuário real, não passa de 7 |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home já dá a primeira frase do roteiro. Com ela, o tour por voz, um celular do time tocando e o fechamento com o valor em R$, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **mas só se o vídeo existir** (X7). Com o vídeo, a Demo blindada e uma ligação real provada, a nota provável é 28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada nos READMEs do web e do mobile |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Confirmado pelo script. Mantenham públicos até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais do script são fictícios: `+5519900000002`, `+5511900000001` com `carlos@rotasul.test`, o exemplo "(11) 91…" de `demo.py:128`, `+5511999999999` e um CPF zerado num mockup do web, e um falso positivo num SVG do keycloak. O risco é de comportamento: `/demo/ligar` está em produção, agora a um clique de `/demo` sem login, e expõe a fala de quem atende em leitura aberta |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy. Se for preciso desligar algo, só pela configuração do ambiente (por exemplo, trunk vazio → 503) |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | A home abre com o caminhão na doca e a estadia registrada. Doca, estadia e o fluxo motorista → recebedor → CCO, nada de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**.
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- Possíveis telefones e CPF no backend (`.env.example:43`, `settings.py:36`, `seed.py:36` e `:105`, `demo.py:128`), no web (mockup `04-trip-dispatch-cadastro`, `dispatch.ts:62,216,292,446`) e no keycloak (`rodar-logo.svg:1`). São todos placeholders ou falso positivo (3).
- O keycloak não tem seção de dependências, link da demo HTTPS nem a separação do que é de terceiros (3).
- Deram OK: X1, X3 e X4 nos quatro, a main em dia com o remote e o README completo em backend, web e mobile.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. A frase da home ("Seu caminhão ficou 11h40 na doca. Agora isso tem registro.") serve de frase de apresentação |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Recomendação: submeter backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK.** Vercel e CloudFront no ar, na HEAD dos dois. No painel, usem `rodar-web-beta.vercel.app/home` (ou `/demo`). Mantenham no ar até o fim da avaliação e confiram em aba anônima |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

1. **Gravar o vídeo de 3 min hoje ou em 29/11 e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Abram com a frase da home, para um júri que nunca viu um caminhão parado.
   - Sigam com `/demo` sem login e o tour por voz, com o celular de alguém do time tocando na ligação ao "recebedor".
   - Mostrem o escalonamento em `/dashboard/operator` e fechem com a estadia em R$ e o OCOREN.
   - Gravem sobre `bd28856` + `7421afa`, que já estão no ar.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **Blindar a Demo, que agora abre sem login.** Se não couber até 29/11, deixem o trunk vazio em produção (503), escondam o cartão de ligação nesse caso e mostrem a ligação só no vídeo.
   - Tirem o IP de `CloudFront-Viewer-Address` ou do **último** valor de `X-Forwarded-For`.
   - Ponham um teto **global** de tours simultâneos e de ligações por hora, guardado no Postgres.
   - Não exponham `FALA_RECEBEDOR` da Demo em leitura aberta.
   - Usem uma lista fechada de etapas no `rodar.control`, e não reiniciem a rota 2 se houver sessão ativa nela.
   - Retorno: **X6 RISCO→OK; H2 7→8 = +1.** Também protege H1 durante os 12 dias de avaliação.
3. **Provar a ligação real no ar e corrigir as declarações.**
   - Exponham `sip_configurado` no `/health`.
   - Façam uma ligação real e um tour completo contra a AWS e registrem em `evidence/` com o `sha`.
   - Deixem a chegada do fluxo do produto ligar por SIP para um número do time.
   - No mesmo passo, corrijam o README do web (l.184, 281 e 313) e o do backend (l.36, tabela de serviços).
   - Retorno: **H1 7→8 = +1**, e tira contradições do "o que é simulado".

## Observações

- Este foi o primeiro ciclo do dia sem descompasso de deploy. Mantenham a ordem até o fim: backend primeiro, conferir o `/health` e só então o web.
- A home nova é a melhor peça de comunicação do projeto até agora, e custa pouco levá-la para o vídeo e para o S1.
- O ritmo segue alto (10 commits no web em 9 horas). Congelem `/home`, `/demo` e `MobileWebDemoPage` assim que o vídeo for gravado, para que o vídeo mostre o que o júri vai abrir.
- Custo: 20 ligações de até 180 s por dia, mais tours de até 15 min sem teto global. O limitador em memória zera a cada deploy e se multiplica pelo `desired_count` do ECS.
- `PLAN.md` segue com fases-modelo (`Phase 1: <title>`) e sem um *Demo path* concreto. O roteiro do vídeo precisa existir antes de gravar.
- Pendências do time, fora da nota: `/registrar rodar-web` e o `/adr` da troca Agora → LiveKit (o `CLAUDE.md` ainda cita a Agora como stack de voz). As mensagens de `4a8e976` e do merge `7421afa` não seguem o formato do `/commit`.
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8).
