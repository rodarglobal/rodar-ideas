# Judge: RODAR (projeto), 2026-11-28 17:27

Gatilho: push na main de rodar-backend bd28856 por HenryFacens.
Repositórios avaliados: rodar-backend bd28856, rodar-web 4ea4fe4, rodar-mobile 97a5802, rodar-keycloak de1817a.

**Nota estimada: 24 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X6 agora em produção com `/demo/ligar`) · Prazo: faltam 2d6h para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261128-1358](judge-20261128-1358.md), 24/40): a nota **fica em 24**. Entraram dois commits, ambos às 17h25, que formam uma única feature: o **tour da Demo guiado pela voz do agente**. O agente pede o celular por voz, narra cada etapa e, no escalonamento, faz uma ligação real para o número confirmado.
- **backend `bd28856`:** `POST /demo/tour` (sala LiveKit só do visitante, agente em modo guia, 10 tours por IP por hora, até 900 s), extração de `_comando_fala`/`_ouvir_falas` e 6 testes novos. O `repos/rodar-backend/score.md` foi refeito às 17h25 no mesmo commit e dá **16/20**, sem mudança. Aceito.
- **web `4ea4fe4`:** `tourVoice.ts` (213 linhas), a escolha entre voz e texto no início do tour, `extractBrazilianMobile` (lê o celular dito por extenso, com 4 testes) e a ligação real (`/demo/ligar`) na etapa de escalonamento. O `score.md` do web é de `70a2414`, 8 commits atrás. Por isso conferi eu mesmo: `npm ci`, `typecheck` sem erros e **156/156 testes** (eram 152). O smoke e2e que quebrava em `70a2414` foi corrigido em `72ee3cd`.
- **mobile `97a5802`:** sem commit novo. Mantém **14/20**.

**Conferido às 17h28 (-03):**
- O `/health` do CloudFront responde `ok` (banco, LLM, LiveKit, Twilio e auth) com **`sha: "a68df4e"`**. `bd28856` ainda não chegou.
- `POST /demo/sessao` e `POST /demo/ligar` devolvem **401** sem token, ou seja, **estão no ar**. A voz ao vivo da Demo web, quebrada às 13h59, voltou a ter backend.
- `POST /demo/tour` devolve **404**.
- Vercel: `/home`, `/login`, `/dashboard`, `/mobile-web` e `/dashboard/mobile-demo` respondem 200. O bundle publicado (`operations-*.js`) **já tem** `/demo/tour`, ou seja, `4ea4fe4` está em produção antes do backend. É o **terceiro** descompasso de deploy no dia. Desta vez o web degrada bem: o tour é opcional ("Começar com voz"), e o erro mostra "Tentar de novo" ou "Só texto".
- `https://rodarglobal.github.io/rodar-mobile/` continua em 404, mas o README do mobile já aponta para `/mobile-web` desde `7cc5f45`.
- Seguem `recebedor_modo: "rtc"` e `ligar_recebedor_na_aproximacao: true`.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min não existe.** Nenhum dos quatro READMEs tem o link (os comentários-lembrete continuam no backend l.44, web l.39 e mobile l.38). Sem o vídeo, o projeto é desclassificado. Faltam 2d6h.
- **RISCO X6 alto, agora em produção: a demo pública liga para qualquer celular brasileiro e publica o que a pessoa disser.**
  - `/demo/ligar` está no ar (401 sem token), e `/auth/sso` dá token sem senha. O próprio web faz isso sozinho: `connectTourVoice` chama `authSso()` e segue.
  - O `aceite` é um booleano mandado pelo cliente. `_ip()` usa o **primeiro** valor de `X-Forwarded-For`, que quem chama controla. Restam 1 ligação por número a cada 10 min e o teto de 20 por dia, em memória.
  - A fala de quem atende vira `FALA_RECEBEDOR` em `/eventos`, `/cco/estado` e `/cco/stream`, todos de leitura aberta.
  - O tour novo aumenta a superfície: o celular agora também é **dito em voz alta** ao modelo realtime, e a ligação sai sozinha na etapa de escalonamento, depois da confirmação no cartão.
  - Ainda não há caso conhecido de dado de terceiro exposto, por isso é RISCO e não FALHA. Basta um curioso digitar o número de outra pessoa para virar FALHA, durante 12 dias de avaliação sem poder fazer commit.
- **RISCO H1 na avaliação: `/demo/tour` não tem teto global.** Um script abre dezenas de sessões realtime de até 15 min, gasta o crédito e pode esgotar a cota de agentes do LiveKit Cloud. Aí o tour **e** o `/demo/sessao` do jurado ficam sem agente. Some a isso que cada `POST /demo/sessao` reinicia a rota 2: dois visitantes ao mesmo tempo zeram a sessão um do outro.
- **Ressalva do tour:** o token do visitante tem `canPublishData`, e o agente fala "exatamente" qualquer texto de até 600 caracteres que chegue por `rodar.control`. Isso permite gravar a voz do RODAR dizendo qualquer coisa. Uma lista fechada de etapas (`{"etapa": 3}`) resolve.
- **H1: o recebedor do fluxo do produto continua não atendendo.** Fora dos cartões da Demo, a chegada continua ligando em modo `rtc` para uma sala que ninguém abre (`nao_atendida`), e "Recebedor avisado" sai antes do atendimento.
- **H1: nenhuma ligação real tem prova contra a AWS.** Não há registro em `evidence/` com `sha`, e o `/health` não informa se o trunk SIP está configurado.
- **Sem mudança:** os dois escalonamentos paralelos; o `acompanhar_twilio` sem fallback para `ringing`; a negação em `_FILA_NA_DOCA` e o ramo `complemento`; a 5e em 3/4; o e2e de voz real só contra backend local; `.idea/` e `.pyc` versionados no mobile; nenhum teste de contrato web↔backend com respostas reais; o cache negativo da Routes API em `FleetMap.tsx`; `tourVoice.ts` sem teste.
- **Declaração incompleta no backend:** a tabela "Serviços externos" diz "Gemini Live", e o agente usa `inference.RealtimeModel(model=settings.livekit_model)`. O Twilio Elastic SIP Trunk não aparece como saída das ligações, e "Simulado / pré-existente" não cita `/demo/ligar` nem `/demo/tour`.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` para em `73f69bd` (não cita `66e13fb`, `a68df4e` nem `bd28856`). `repos/rodar-web/STATUS.md` para em `4a8e976` (não cita `e284908`, `e2095ad` nem `4ea4fe4`). Rodem `/registrar` nos dois.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | bd28856 | 8 | 8 | **16** | `repos/rodar-backend/score.md` (17h25, mesmo commit). O tour é bem testado, mas repete o IP contornável e o limitador em memória, e não tem teto global |
| rodar-web | 4ea4fe4 | 8 | 7 | **15** | Conferido pelo judge projeto (o `score.md` é de `70a2414`). 156/156 testes e `typecheck` limpo. Volta a 15: o backend `a68df4e` está no ar e a voz ao vivo tem rota de novo, e o tour sem backend cai para texto com escolha clara. H2 não sobe: `tourVoice.ts` não tem teste, não há teste de contrato e o web foi publicado antes do backend pela terceira vez |
| rodar-mobile | 97a5802 | 7 | 7 | **14** | Sem commit desde a rodada anterior. Mantém. O `score.md` (13/20, `cd9f62e`) é anterior ao link corrigido para `/mobile-web` |
| rodar-keycloak | de1817a | 4 | 6 | **10** | Estimativa do judge projeto. Sem commit desde 26/11 |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. Todos os links abrem (Vercel 200, CloudFront `ok`), e a voz ao vivo voltou a ter backend (`/demo/sessao` 401 em vez de 404). A voz real tem prova em aparelho (20/20, estadia de R$ 405,00 vinda do backend). Um tour em que o agente explica a doca por voz e depois liga para o celular do jurado é o que um júri que não instala nada precisa. Mas às 17h28 o tour ainda era 404, nenhuma ligação real tem prova contra a AWS, qualquer visitante pode esgotar o agente da Demo, o recebedor do fluxo do produto continua `nao_atendida` e o vídeo não existe. Sobe para 8 com `bd28856` no ar, uma ligação real registrada e teto global no tour |
| H2 | Implementação técnica | 7 | Mantém. Pontos fortes: a cascata SIP → PSTN → RTC, o despacho do agente por metadata no JWT, a sala única por tour com teto de duração, a refatoração de `_comando_fala`, o `extractBrazilianMobile` testado com número por extenso e correção, os guards de shape no `ApiClient` e 156 + 438 + 140 testes com CI. Não sobe: endpoints públicas que gastam dinheiro e ligam para terceiros confiam num cabeçalho do cliente, guardam limite em memória e não têm teto global; a transcrição de quem atende fica aberta; o canal de controle aceita texto livre; e o contrato web↔backend segue sem teste com respostas reais, com o web publicado antes do backend três vezes no dia |
| H3 | Impacto | 7 | Mantém. A dor tem fonte brasileira: IER 2025 (5h09 de espera média, 11h40 em CD na Grande SP) e CNTA 2025 (91% não recebem a estadia). O benefício está estimado em R$ por entrega, e o OCOREN liga o produto ao TMS. O tour narrado, que explica a franquia de 5 h e a Lei 11.442 para quem nunca viu uma doca, é bom para jurados de dados, produto e growth. Sem piloto nem usuário real, não passa de 7 |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Com a doca em uma frase, a voz real no celular, a ligação real ao "recebedor" e o fechamento com o valor em R$, a nota provável é 6-7. O tour por voz pode servir de espinha do roteiro |
| | **Total** | **24/40** | Passa dos 20 por 4 pontos, **mas só se o vídeo existir** (X7). Com o vídeo, o backend no ar e a Demo blindada, a nota provável é 28/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | OK, precisa de humano | A origem no UNMUTE by Agora (21 e 22/11, público) está declarada no README do mobile e do web |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | O script confirmou nos quatro. Manter públicos até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK no código, **RISCO alto** na demo | Os literais apontados pelo script são fictícios: `+5519900000002`, `+5511900000001` com `carlos@rotasul.test`, o exemplo "(11) 91…" do `demo.py`, `+5511999999999` como exemplo E.164 e um CPF zerado num mockup do web, e um falso positivo num SVG do keycloak. O risco é de comportamento: `/demo/ligar` está no ar, liga para números digitados ou ditos por qualquer pessoa e expõe a fala de quem atende em leitura aberta. Os testes do web usam `(31) 99157-0000`, que nunca é discado, mas troquem pelo padrão `9000000xx` |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Cada push faz deploy (AWS e Vercel). De 01/12 a 12/12, nada de push, merge ou redeploy. A Demo só pode ser desligada pela configuração do ambiente (por exemplo, trunk vazio → 503) |
| X9 | Time de 1 a 4, todos na final | precisa de humano | São 4 pessoas. Confirmar no painel |
| X10 | Enquadramento | OK | Doca, estadia e fluxo de informação entre motorista, recebedor e CCO. O prompt do tour fala de franquia, Lei 11.442 e escalonamento, não de saúde do motorista |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS**.
- Nenhum dos quatro READMEs tem o link do vídeo (4).
- X6 por telefones no backend (`.env.example:43`, `settings.py:36`, `seed.py:36` e `:105`, `demo.py:128`), no web (mockup `04-trip-dispatch-cadastro`, `dispatch.ts`) e no keycloak (`rodar-logo.svg`). São 3 falsos positivos.
- O keycloak não tem seção de dependências, link da demo HTTPS nem a separação do que é de terceiros (3).
- Deram OK: X1, X3 e X4 nos quatro, a main em dia com o remote e o README completo em backend, web e mobile.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Recomendação: submeter backend, web e mobile. O keycloak só entra se o README ganhar dependências, terceiros e links |
| S4 | Demo HTTPS no ar | **OK, com ressalva.** Vercel e CloudFront no ar, e a voz ao vivo voltou. O tour por voz falha até `bd28856` chegar (cai para texto). No painel, usem `rodar-web-beta.vercel.app/home`. Mantenham no ar até o fim da avaliação e confiram em aba anônima |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

1. **Gravar o vídeo de 3 min e pôr o link no painel e nos 3 READMEs** (backend l.44, web l.39, mobile l.38).
   - Comecem pela doca em uma frase, para um júri que nunca viu um caminhão parado.
   - Usem o tour por voz como espinha: o agente explica, o celular simulado avança, e o celular de alguém do time toca na ligação ao "recebedor", com doca e horário aparecendo no painel.
   - Mostrem o escalonamento e o operador em `/dashboard/operator` e fechem com a estadia em R$ e o OCOREN.
   - Gravem sobre o `sha` final já no ar (conferido no `/health`).
   - Retorno: **X7 RISCO→OK; H4 3→6 = +3.** É o que evita a desclassificação.
2. **Blindar a Demo agora, porque `/demo/ligar` já está em produção.** Se não couber até 29/11, deixem o trunk vazio em produção (503) e mostrem a ligação só no vídeo.
   - Tirem o IP de `CloudFront-Viewer-Address` ou do **último** valor de `X-Forwarded-For`.
   - Ponham um teto **global** de tours simultâneos e de ligações por hora, guardado no Postgres.
   - Não persistam `FALA_RECEBEDOR` da Demo em leitura aberta. Se o web precisa da conversa ao vivo, devolvam um token de leitura válido só para aquela ligação.
   - No tour, troquem o texto livre de `rodar.control` por uma lista fechada de etapas, e não reiniciem a rota 2 se já houver sessão ativa nela.
   - Retorno: **X6 RISCO→OK; H2 7→8 = +1.** Também protege H1 durante os 12 dias de avaliação.
3. **Provar o produto no ar, em 29/11.**
   - Confiram que o `/health` mostra `bd28856` (ou a HEAD) e exponham `sip_configurado`.
   - Façam uma ligação real e um tour completo contra a AWS e registrem em `evidence/` com o `sha`.
   - Na mesma passada, deixem a chegada do fluxo do produto ligar por SIP para um número do time (e não `nao_atendida` em `rtc`), e só registrem "Recebedor avisado" depois do atendimento.
   - Retorno: **H1 7→8 = +1.**

## Observações

- A direção está certa: um guia por voz que explica a doca e termina com o celular do jurado tocando é memorável para um júri de produto e growth. O problema continua sendo o mesmo das duas rodadas anteriores: ferramenta pública com confiança de ferramenta interna e front publicado antes do back.
- O web aprendeu com o descompasso das 13h59: o tour trata 503 e 429, oferece "Só texto" e nunca trava a Demo. Falta o mesmo cuidado no `liveVoice`, que segue sem fallback para `createLiveKitToken`.
- Ordem de deploy na reta final: backend primeiro, conferir o `/health` e só então o web.
- Custo: 20 ligações de até 180 s por dia, mais tours de até 15 min sem teto global. O limitador em memória zera a cada deploy e se multiplica pelo `desired_count` do ECS.
- `PLAN.md` segue sem *Demo path* concreto, e o roteiro do vídeo precisa existir antes de gravar.
- Pendências do time, fora da nota: `/registrar` no backend e no web, e o `/adr` da troca Agora → LiveKit (o `CLAUDE.md` ainda cita a Agora como stack de voz). O `score.md` do web (`70a2414`) e o do mobile (`cd9f62e`) estão atrás da HEAD.
- De 01/12 a 12/12 não pode haver commit nem redeploy (X8).
