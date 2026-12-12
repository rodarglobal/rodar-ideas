# Judge: RODAR (projeto, final presencial), 2026-12-12 13:37

Gatilho: push na main de rodar-web 010ba34 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend c970cbd, rodar-web 010ba34, rodar-mobile 10e2dfa, rodar-keycloak b9b5639.

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (fraude ou dado inflado na afirmação sobre a Heineken, agora com "medido"; X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · Regressões: 1 leve (o ponto forte "separa real de estimativa" ficou mais fraco)

**Comparação com o relatório anterior** ([judge-20261212-1330](judge-20261212-1330.md), 28/40): a nota fica igual, e o risco sobe mais um degrau. Entrou um commit no `rodar-web`, `010ba34` (13:35, 3 arquivos, +7/−7), só de texto:
- "avaliou o dimensionamento" vira "**mediu e avaliou**", e "avaliado pelo coordenador" vira "**medido e avaliado com** o coordenador de transporte da Heineken" (`home.ts` pt/en, README, `evidence/validacao-campo.md:35`);
- os números não mudaram (TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi, R$ 1.200 por caminhão por ano);
- o relatório anterior pediu para trocar "avaliado" por "comentado". O commit foi na direção oposta.

O backend, o mobile e o keycloak não mudaram.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (13:35, `010ba34`, working tree): **16/20** (H1 8, H2 8), feito sobre o HEAD. Aceito.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`): anterior ao HEAD `c970cbd`, mas desde então só mudaram README, `.idea` e `.gitignore` (conferido nos relatórios de hoje). Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (30/11, `647743f`): anterior ao HEAD `10e2dfa`, só mudaram o link do vídeo, `.idea`, um `.pyc` e `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) sem score próprio. Mantenho a estimativa de **10/20**.

**Conferido às 13h37 (−03):**
- `/home`: 200, TTFB 57 ms, 24.706 B. O HTML tem "medido e avaliado" (2x), "mediu e avaliou" (1x), "não medições" (1x) e "Ainda não há piloto" (1x).
- Monorepo enviado `rodarglobal/rodar`: HEAD `cdad052`. Os SHA-1 de `rodar-web/src/assets/locales/home.ts`, `evidence/validacao-campo.md` e `README.md` são iguais aos do `010ba34`. **Código enviado e site no ar batem.**
- A voz não foi testada.

## Alertas

- **RISCO (fraude ou dado inflado, pode desclassificar): a afirmação sobre a Heineken escalou três vezes em 24 minutos, sem prova no repo.**
  - `30ef756` (13:11): "Opinião pessoal, não fala pela empresa", formulário com 2 respostas.
  - `064bcda` (13:28): "citação autorizada por escrito", 20 respostas, dimensionamento "avaliado pelo coordenador".
  - `010ba34` (13:35): o coordenador "mediu e avaliou" o dimensionamento.
  - Um Devin que leia o `git log -p` vê a sequência inteira. Faltam no `validacao-campo.md` o registro da autorização (cargo de quem autorizou, data, meio, quem guarda o original fora do git), o resumo agregado das 20 respostas e quem aplicou o formulário. Sem isso, voltem ao texto de `30ef756` antes de qualquer envio.
- **Contradição interna nova (V3, V1 e palco): "medido" contra "não medições".** O mesmo `validacao-campo.md` diz, na linha 35, "Dimensionamento de mercado medido e avaliado" e, na linha 55, "São **relatos**, não medições". TAM e SAM são estimativa de cima para baixo com dados públicos (frota ANTT, ETCs, premissas de 20%, 25% e 40 veículos). Ninguém "mede" premissa. A linha 43 segue com "nenhuma resposta é apoio ou endosso", e "medido e avaliado com" soa mais como endosso que antes. Para o V3, contradição custa −1 cada. Se o deck diz "medido", corrijam o deck, não copiem para o site.
- **REGRESSÃO leve (ponto forte "separa real de estimativa"):** o dimensionamento, estimativa do time, aparece como "medido" na home, no `llms.txt` e no README.
- **RISCO (X6, baixo):** "Coordenador de transporte da Heineken, fábrica de Itu" identifica uma pessoa pelo cargo. O OK depende da autorização declarada, não comprovada.
- **RISCO, X1 (histórico importado):** o monorepo veio por `git subtree`, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) presentes, ou justificativa aceita.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios ficam públicos até 15/12.
- **Precisa de humano, H1:** a voz, o diferencial do pitch, não tem sessão real registrada desde 30/11.
- **A simulação do `/judge final` está velha:** a de 12h35 (7,91) avaliou o site em `b3a313f` e o monorepo em `429afbf`. Desde então entraram `30ef756`, `064bcda` e `010ba34`. Faltam 53 min para 14h30. Rodem `/judge final` antes de gastar um crédito, depois de decidir o texto da Heineken.
- **Ainda vale:** `rodar-web/README.md:42` diz que a fala na ligação da demo "não é gravada nem transcrita", e o backend transcreve no canal `fala_demo`.
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20, 186/186). Faltam `b3a313f`, `30ef756`, `064bcda` e `010ba34`; a suíte tem 188 testes. Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só README e `.idea`) |
| rodar-web | 010ba34 | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito às 13h35 sobre o HEAD) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só vídeo e `.idea`/`.pyc`) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém, e *precisa de humano*. O caminho em texto está no ar ponta a ponta: `/home` 200 em 57 ms, painel DEMO com R$ 525, tour do app e OCOREN. O `010ba34` só troca texto. A voz segue sem sessão real desde 30/11. Com voz e ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Mantém. Texto de uma fonte só (`home.ts`) para página, fallback e `llms.txt`, 188/188 e lint limpo (score do repo). Monorepo `cdad052` bate por hash. Contra: nenhuma CI na raiz do monorepo, `MobileWebDemoPage.tsx` com ~1.200 linhas, e-mail e `SITE_URL` duplicados, Keycloak fora do backend. Base: ~515 testes no backend, 188 no web, 140 no mobile, OpenTofu/AWS, LiveKit Agents, SIP e SSE |
| H3 | Impacto | 8 | Mantém, com mais risco. Caminhão parado na doca com fontes citáveis (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA: 91%; Lei 11.442). "14 de 20 motoristas esperaram mais de 5 h" e uma indústria nomeada seriam a evidência brasileira mais forte, **se verificáveis**. "Mediu o dimensionamento" não acrescenta impacto e convida o júri de economia a desconfiar. Sem piloto nem efeito medido, não chega a 9. Lido como inflado, cai para **6 ou 7** |
| H4 | Comunicação (apresentação na final) | 6 | Mantém, *precisa de humano*. Com demo ao vivo, deck e site com os mesmos números **e as mesmas palavras** ("estimativa", não "medido") e fecho com resultado e pedido, vai a **7** |
| | **Total** | **28/40** | Passa dos 20, que já não contam na final. Faixa: **26** (Heineken lida como inflada e voz caindo) a **30** (voz ao vivo e prova verificável). Desempate: H1 primeiro |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| — | Fraude ou prompt injection (final) | **RISCO** | Sem texto escondido nem instrução para robô (fallback visível). O risco é a escalada "opinião pessoal" → "autorizada, 20 respostas" → "mediu" em 24 min, sem prova |
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak). Monorepo com histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | Datas batem; AvisAI de 21-22/11 declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro públicos e não fork; monorepo responde ao `ls-remote` anônimo (`cdad052`) |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK, com RISCO baixo | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), o exemplo em `demo.py:144`, o placeholder `+5511999999999` (`dispatch.ts:62,216,292,446`, `docs/RODAR-telas/.../index.html:79`) e `rodar-logo.svg` (keycloak). Fora do script: cargo e fábrica identificam uma pessoa |
| X7 | Submissão até 30/11 | OK | Finalista |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `b3a313f`, `30ef756`, `064bcda` e `010ba34` (13:35) estão na janela da final. Backend e mobile: 11:30 de 12/12 |
| X9 | Todos presentes na final | precisa de humano | Quatro no local, ou justificativa aceita |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central, em horas e R$ |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS**, os mesmos de 13h30.
- X6: possíveis telefones no backend e no web e falso positivo no SVG do keycloak, todos fictícios.
- README do keycloak sem seção de dependências e sem separar terceiros (o README raiz do monorepo cobre; protótipo fora da demo).
- OK: X1, X3 e X4 nos quatro; nenhum `.env` nem credencial versionados; main em dia; links de demo e vídeo e declaração do simulado no backend, web e mobile. Submissão encerrada e congelamento terminado.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: monorepo `rodarglobal/rodar@cdad052` tem o `010ba34` que está no ar (3 arquivos conferidos por hash) |
| S4 | Demo HTTPS no ar | OK: `/home` 200, TTFB 57 ms. Voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok |
| Site: fatos com fonte citável | ok (`HOME_SOURCES` sem mudança) |
| Site: transparência sobre o fictício e "sem piloto" | ok ("Ainda não há piloto" no HTML), mas **REGRESSÃO leve** em "separa real de estimativa": o dimensionamento aparece como "medido" |
| Site: `llms.txt`, fallback e HTTP 200 | ok |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok, nenhum código mudou |
| Slides | não avaliado neste modo (use `/judge final`) |

## Maior retorno (até 14h30, e depois para o palco)

1. **Trocar "medido e avaliado com" por "estimativa nossa, com premissas revisadas com o coordenador de transporte da Heineken", no site e no deck, e decidir a prova da Heineken (10-15 min, um push no web e no monorepo no mesmo minuto).** Com a autorização por escrito: registrar no `validacao-campo.md` cargo de quem autorizou, data, meio, quem guarda o original, resumo agregado das 20 respostas e quem aplicou. Sem ela: voltar ao texto de `30ef756`. Protege H3 8 (pode cair a 6 ou 7), evita −1 no V3 por contradição, devolve o ponto forte "separa real de estimativa" e afasta a leitura de fraude. No mesmo push, corrigir `rodar-web/README.md:42` ("nem transcrita").
2. **Provar a voz agora, em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz** e uma ligação real), e gravar a tela como reserva para o palco. Se aparecer `voz_indisponivel`, recarregar o crédito do provedor (configuração, sem commit). **H1 6→7 e H4 6→7 = +2.** 10 min.
3. **Rodar `/judge final` com o site e o monorepo do momento e o deck, e reenviar uma vez antes de 14h30** só se a geral simulada passar de 6,81 + 0,3. O último envio conta mesmo se for pior. Depois do envio, nenhum push. Deck com os mesmos números e palavras do site vale **H4 +1** no palco. 15-25 min.

## Observações

- A mensagem do `010ba34` diz "como no deck". Se o deck diz que o coordenador "mediu" o mercado, o V3 (Nemotron, duro com números) vai ler a mesma contradição nos dois lugares.
- Três commits de texto sobre a mesma afirmação em 24 min, no dia da final, é o padrão que mais custa credibilidade. Decidam o texto final uma vez e parem.
- O TAM usa a frota total de tração, autônomos incluídos, e o SAM conta só ETCs: coerente com quem paga, mas vale uma frase no deck.
- Custo da hora parada: deck R$ 146/h, site R$ 226,95/h (DECOPE/NTC). Resposta pronta: "usamos o mais conservador".
- Depois da final, rodem `/registrar` para web, backend e mobile.
