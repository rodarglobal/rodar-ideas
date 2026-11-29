# Judge: RODAR (projeto), 2026-11-29 00:26

Gatilho: push na main de rodar-web 8f687f7 por lucaslco1.
Repositórios avaliados: rodar-backend bd28856, rodar-web 8f687f7, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 com `/demo/ligar` em produção) · Prazo: faltam 1d23h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-2057](judge-20261128-2057.md), 24/40): a nota **fica em 24**. Só o web mudou, e só na home e no README. Os três bloqueios seguem abertos pelo terceiro relatório seguido: o vídeo não existe, a Demo não foi blindada e não há prova de ligação real contra a AWS.
- **web `8f687f7`** (merge de `4a5db7b` e `a850ed5`): a home ganhou a seção **Fontes**, com 6 documentos públicos linkados (IER 2025/SETCESP, Lei 11.442, ANTT, CNTA, NTC e STF). A história 3D conta a viagem em 5 frases, o carregamento caiu para 0,6 s/2,5 s e a calculadora parou de prometer que "a frota recupera" dinheiro. O `repos/rodar-web/score.md` foi refeito às 00h24 sobre `8f687f7` e dá **15/20** (163/163 testes, typecheck, lint e build). Aceito.
- **backend `bd28856`:** sem commit novo. O `score.md` é do mesmo commit e dá **16/20**. Aceito.
- **mobile `97a5802`:** sem commit novo. Mantém **14/20**, a estimativa do judge projeto. O `score.md` (13/20) é de `cd9f62e`, anterior à HEAD, e as diferenças são só de README.
- **keycloak `de1817a`:** sem commit desde 26/11. Mantém 10/20.

**Conferido às 00h26 (-03):**
- O `/health` do CloudFront responde `ok` (banco, LLM, LiveKit, Twilio e auth) com **`sha: "bd28856"`**, a HEAD do backend.
- Na Vercel, `/`, `/home`, `/demo`, `/dashboard/operator` e `/mobile-web` respondem 200. Segundo o score do web, o bundle publicado já tem a seção de fontes.
- `POST /demo/ligar` sem token devolve **401**, ou seja, está no ar.
- Seguem `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`. O `/health` ainda não informa se o trunk SIP está configurado.
- `_ip()` em `backend/app/api/demo.py:57` continua lendo `x-forwarded-for`, e não houve commit no backend desde o último relatório.
- Os três READMEs ainda têm o comentário-lembrete do vídeo: backend na l.44, web na l.39 e mobile na l.38.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe, e faltam menos de 48h.** Nenhum dos quatro READMEs tem o link. Os `tour.mp4` de 1 min (web e mobile) não contam como o vídeo de submissão, e o do mobile foi gravado com voz simulada. Sem o vídeo, o projeto é desclassificado. A home de `8f687f7` está pronta para abrir o vídeo, então não falta mais nada para gravar.
- **RISCO X6 alto, em produção, sem mudança.**
  - `/demo` abre sem login, e `/auth/sso` dá token sem senha.
  - `/demo/ligar` liga para qualquer celular brasileiro. O aceite é um booleano do cliente, o IP vem do primeiro `X-Forwarded-For` (que quem chama controla) e o teto diário fica em memória.
  - A fala de quem atende vira `FALA_RECEBEDOR` em `/eventos`, `/cco/estado` e `/cco/stream`, que têm leitura aberta.
  - Basta alguém digitar o número de outra pessoa para isso virar FALHA, e a avaliação dura 12 dias sem poder fazer commit. A saída mínima, que não exige código, é deixar o trunk vazio em produção (503) antes de 30/11.
- **RISCO H1 na avaliação:** `/demo/tour` não tem teto global, então um script pode esgotar o crédito e a cota de agentes do LiveKit. Cada `POST /demo/sessao` reinicia a rota 2, então dois jurados ao mesmo tempo zeram a sessão um do outro. O `rodar.control` aceita texto livre de até 600 caracteres, que o agente fala como recebe.
- **H1: o cartão "Receba a ligação do agente" pode não tocar na mão do júri.** Nenhuma ligação real contra a AWS foi registrada em `evidence/`. No fluxo do produto, a chegada ainda liga em modo `rtc` para uma sala que ninguém abre (`nao_atendida`).
- **As declarações que o júri lê continuam se contradizendo (terceiro relatório seguido).** O commit `a850ed5` mexeu no README do web e não corrigiu nada disto:
  - web, l.313: "sem áudio, SIP ou chamada telefônica", contra a ligação real e o tour por voz;
  - web, l.184 e 281: "Agora RTC", que saiu do código;
  - backend, l.36: o app do motorista "não tem demo web própria", mas `/mobile-web` está no ar. A tabela de serviços externos do backend ainda cita "Gemini Live" e não cita o Twilio SIP.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para em `7421afa` e ainda diz que a home cita os 11h40 "sem citar a fonte", o que `4a5db7b` resolveu. `repos/rodar-mobile/STATUS.md` para em `7cc5f45`. Rodem `/registrar rodar-web`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | bd28856 | 8 | 8 | **16** | `repos/rodar-backend/score.md` (28/11 17h25, mesmo commit). No ar na HEAD. Continuam o IP contornável, o limitador em memória e a falta de teto global |
| rodar-web | 8f687f7 | 8 | 7 | **15** | `repos/rodar-web/score.md` (29/11 00h24, mesmo commit). 163/163 testes, seção Fontes. Continuam abertos o contrato de `/cco/estado`, o cache negativo da Routes API e o README contraditório |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Estimativa do judge projeto, sem commit novo. O `score.md` (13/20) é de `cd9f62e` |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Backend e web estão no ar na HEAD, as rotas públicas abrem, e `/demo` entra sem login com tour por voz. A voz real tem prova em aparelho (e2e 20/20 no mobile). O carregamento mais curto ajuda o jurado com pressa. Não sobe porque nenhuma ligação real foi registrada contra a AWS, qualquer visitante pode esgotar o agente ou reiniciar a rota 2 de outro, e o recebedor do fluxo do produto termina `nao_atendida`. O vídeo, que é o plano B do item 7.3, também não existe |
| H2 | Implementação técnica | 7 | Mantém. O ciclo foi limpo: as fontes ficam separadas do texto, em pt-BR e en, e têm teste e passo de e2e. Os pontos fracos seguem os mesmos. As endpoints que gastam dinheiro e ligam para terceiros confiam num cabeçalho do cliente e não têm teto global, a transcrição fica em leitura aberta, e não há teste de contrato entre web e backend |
| H3 | Impacto | 7 | Mantém, agora no topo da faixa. A home mostra os números **com a fonte linkada**: IER 2025 (5h09 de espera média, 11h40 em CD na Grande SP), CNTA (91% não recebem a estadia), Lei 11.442, ANTT e STF. A estadia sai em R$ por entrega, e o OCOREN liga o produto ao TMS. Isso era a evidência brasileira que faltava ficar visível para um júri sem ninguém de logística. Não vai a 8 porque o benefício ainda é estimado, sem conversa com transportadora, recebedor ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. A home já tem a frase de abertura e agora também a prova (Fontes). Com o roteiro abaixo, a nota provável é 6-7 |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **mas só se o vídeo existir** (X7). Com o vídeo, a Demo blindada e uma ligação real provada, a nota provável é 28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada nos READMEs do web e do mobile |
| X3 | Licença | OK | Os quatro têm LICENSE (MIT) |
| X4 | Públicos até 15/12 | OK | Confirmado pelo script. Mantenham públicos até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais do script são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` com `carlos@rotasul.test` (`seed.py`), o exemplo de `demo.py`, `+5511999999999` em `dispatch.ts` e um CPF zerado num mockup do web, e um falso positivo em `rodar-logo.svg` no keycloak. O risco é de comportamento: `/demo/ligar` está em produção, a um clique de `/demo` sem login, e expõe a fala de quem atende em leitura aberta |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy. Se for preciso desligar algo, só pela configuração do ambiente (por exemplo, trunk vazio → 503) |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4. Confirmar no painel |
| X10 | Enquadramento | OK | A home abre com o caminhão na doca e a estadia registrada, e as fontes são de logística (SETCESP, NTC, ANTT). O fluxo é motorista → recebedor → CCO, sem falar de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**.
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- Possíveis telefones no backend (`.env.example`, `settings.py`, `seed.py`, `demo.py`), no web (`dispatch.ts` e um html em `docs/RODAR-telas`) e no keycloak (`rodar-logo.svg`). São todos placeholders ou falso positivo (3).
- O keycloak não tem seção de dependências, link da demo HTTPS nem a separação do que é de terceiros (3).
- Deram OK: X1, X3 e X4 nos quatro, nenhum `.env` versionado, nenhum padrão de credencial, a main em dia com o remote e o README completo em backend, web e mobile.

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

Com menos de 48h, a prioridade é o que evita desclassificação e o que sobe H1 e H3.

1. **Gravar o vídeo de 3 min em 29/11 e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Abram com a frase da home e mostrem um segundo da seção Fontes.
   - Sigam com `/demo` sem login e o tour por voz, com o celular de alguém do time tocando na ligação ao "recebedor".
   - Mostrem o escalonamento em `/dashboard/operator` e fechem com a estadia em R$ e o OCOREN.
   - Gravem sobre `bd28856` + `8f687f7`, que já estão no ar, e congelem `/home`, `/demo` e `MobileWebDemoPage` depois.
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **Blindar a Demo, ou desligar a ligação em produção.** Se o código não couber até 30/11, deixem o trunk vazio (503), escondam o cartão quando vier 503 e mostrem a ligação só no vídeo.
   - Tirem o IP de `CloudFront-Viewer-Address` ou do **último** valor de `X-Forwarded-For`.
   - Ponham um teto **global** de tours simultâneos e de ligações por hora, guardado no Postgres.
   - Não exponham `FALA_RECEBEDOR` da Demo em leitura aberta.
   - Usem uma lista fechada de etapas no `rodar.control`, e não reiniciem a rota 2 se houver sessão ativa nela.
   - Retorno: **X6 RISCO→OK; H2 7→8 = +1.** Também protege H1 durante os 12 dias de avaliação.
3. **Provar a ligação real no ar e corrigir as declarações.**
   - Exponham `sip_configurado` no `/health`.
   - Façam uma ligação real e um tour completo contra a AWS e registrem em `evidence/` com o `sha`.
   - No mesmo commit, corrijam o README do web (l.184, 281 e 313) e o do backend (l.36 e a tabela de serviços).
   - Retorno: **H1 7→8 = +1**, e o "o que é simulado" deixa de se contradizer.

## Observações

- A seção Fontes é a escolha certa para um júri de dados, produto e economia. A home está pronta: não mexam mais nela antes do vídeo.
- O ciclo foi todo de home e README. O tempo restante rende mais no vídeo e na blindagem do que em mais polimento visual.
- Mantenham a ordem de deploy até o fim: backend primeiro, conferir o `/health` e só então o web.
- Custo: 20 ligações de até 180 s por dia, mais tours de até 15 min sem teto global. O limitador em memória zera a cada deploy e se multiplica pelo `desired_count` do ECS.
- `PLAN.md` segue com fases-modelo e sem um *Demo path* concreto. O roteiro do vídeo precisa existir antes de gravar.
- Pendências do time, fora da nota: `/registrar rodar-web` e o `/adr` da troca Agora → LiveKit (o `CLAUDE.md` ainda cita a Agora como stack de voz). A mensagem do merge `8f687f7` não segue o formato do `/commit`.
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8).
