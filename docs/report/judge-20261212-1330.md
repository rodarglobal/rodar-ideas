# Judge: RODAR (projeto, final presencial), 2026-12-12 13:30

Gatilho: push na main de rodar-web 064bcda por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend c970cbd, rodar-web 064bcda, rodar-mobile 10e2dfa, rodar-keycloak b9b5639.

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (fraude/dado inflado na afirmação sobre a Heineken; X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · Regressões: nenhuma (uma frase de transparência ficou mais fraca)

**Comparação com o relatório anterior** ([judge-20261212-1313](judge-20261212-1313.md), 28/40): a nota fica igual, mas o risco subiu. Entrou um commit no `rodar-web`, `064bcda` (13:28, 4 arquivos, +38/−25), só de texto e teste:
- a fonte da indústria passa a ser o "Coordenador de transporte da Heineken, fábrica de Itu (SP) · citação autorizada por escrito" (`home.ts`, README, `evidence/validacao-campo.md:24`);
- o formulário dos motoristas vai de **2 para 20 respostas** ("14 dos 20 (70%) esperaram mais de 5 horas", "pesquisa interna na fábrica da Heineken em Itu");
- o FAQ e a `validacao-campo.md` ganham TAM R$ 2,04 bi, SAM R$ 121,4 mi e SOM R$ 1,2 mi, "avaliado pelo coordenador de transporte da Heineken". As contas fecham, e os R$ 1.200 por ano batem com os R$ 100 por mês do `Offer`.

O backend, o mobile e o keycloak não mudaram desde 11h30 (backend e mobile) e 30/11 (keycloak).

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (13:28, `064bcda`, working tree): **16/20** (H1 8, H2 8). Foi feito sobre o HEAD. Aceito, e reconferi a produção e o monorepo.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`): anterior ao HEAD `c970cbd`, mas de lá para cá só mudaram o README, o `.idea` e o `.gitignore` (conferido nos relatórios de hoje e no `git log`). Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (30/11, `647743f`): anterior ao HEAD `10e2dfa`, mas só mudaram o link do vídeo, o `.idea`, um `.pyc` e o `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não mudou. Mantenho a estimativa de **10/20**.

**Conferido às 13h31 (−03):**
- `/home`: 200, TTFB 106 ms, 24.678 B, com 7 menções a "Heineken" no HTML.
- Monorepo enviado `rodarglobal/rodar`: HEAD `a22bfba` (16:28Z). Os hashes de `rodar-web/evidence/validacao-campo.md`, `src/assets/locales/home.ts`, `README.md` e `tests/home.test.mjs` são iguais aos do `064bcda`. **Código enviado e site no ar batem.**
- A voz não foi testada.

## Alertas

- **RISCO (fraude ou dado inflado, pode desclassificar): a afirmação "avaliados com a Heineken" não tem prova no repositório, e o histórico do git trabalha contra ela.**
  - Em `30ef756` (13:11), `validacao-campo.md:24` dizia "Opinião pessoal, não fala pela empresa", e a seção *Limites* dizia "O formulário teve 2 respostas". Dezessete minutos depois, em `064bcda`, a mesma pessoa fala com "citação autorizada por escrito" da empresa, e o formulário tem 20 respostas, de "nov. e dez.".
  - As linhas 4 e 5 (um autônomo de granel e grãos, 25/11, e um agregado de carga seca, 30/11) passam a ser "duas das respostas" de uma pesquisa interna numa fábrica de bebidas. Isso é pouco plausível sem explicação.
  - O subject do commit diz "avaliados com a Heineken". Um Devin que leia o `git log -p` vê tudo isso de uma vez.
  - Se a autorização existe, registrem no `validacao-campo.md` o cargo de quem autorizou, a data, o meio e quem guarda o original fora do git, mais o resumo agregado das 20 respostas e quem aplicou o formulário. Se não existe por escrito, **voltem ao texto de `30ef756` antes de qualquer envio**. Marca de terceiro sem autorização também traz risco jurídico.
- **Contradição interna nova (V3 e palco):** o FAQ e a `validacao-campo.md` dizem "dimensionamento avaliado pelo coordenador de transporte da Heineken", o que soa como endosso, e a mesma *Privacidade* diz "nenhuma resposta é apoio ou endosso". Troquem "avaliado" por "comentado", ou digam o que ele disse.
- **RISCO (X6, baixo):** "Coordenador de transporte da Heineken, fábrica de Itu" identifica uma pessoa pelo cargo, mesmo sem o nome. O que sustenta o OK é a autorização declarada, que não está comprovada.
- **Transparência mais fraca (não é regressão plena):** a `note` da home perdeu "ninguém cronometrou as esperas". Os *Limites* da `validacao-campo.md` ainda dizem "relatos, não medições", e "Ainda não há piloto" continua.
- **RISCO, X1 (histórico importado):** o monorepo veio por `git subtree`, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes. O `HACKATHON.md` registra "4 credenciados e 3 pessoas presentes": se um faltar, precisa de justificativa aceita.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Precisa de humano, H1:** a voz, o diferencial do pitch, não tem sessão real registrada desde 30/11.
- **A simulação do `/judge final` está velha:** a de 12h35 (7,91) avaliou o site em `b3a313f` e o monorepo em `429afbf`. Desde então entraram `30ef756` e `064bcda`, e o link ao vivo mudou duas vezes. Faltam 59 min para 14h30. Rodem `/judge final` antes de gastar um crédito, e decidam a questão da Heineken antes disso.
- **Confiram o deck:** TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi, R$ 1.200 por caminhão por ano e "14 de 20 (70%)" precisam ser os mesmos números do site. Número diferente entre site e slides é contradição para o V3.
- **Ainda vale:** `rodar-web/README.md:42` diz que a fala na ligação da demo "não é gravada nem transcrita", e o backend transcreve no canal `fala_demo`.
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20, "186/186 unit"). Faltam `b3a313f`, `30ef756` e `064bcda`, e a suíte tem 188 testes. Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só mudaram o README e o `.idea`, conferido) |
| rodar-web | 064bcda | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito às 13h28 sobre o HEAD) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só mudaram o vídeo e o `.idea`/`.pyc`, conferido) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém, e *precisa de humano*. O caminho em texto está no ar ponta a ponta: `/home` 200 em 106 ms, painel DEMO com R$ 525, tour do app e OCOREN. O `064bcda` só mexe em texto. Não sobe a 7 porque a voz segue sem sessão real desde 30/11. Com a voz e a ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Mantém. O texto novo sai da mesma fonte (`home.ts`) para a página, o fallback e o `llms.txt`, com teste (188/188, lint limpo, segundo o score do repo). O monorepo `a22bfba` tem os mesmos arquivos. Contra: o teste agora fixa a afirmação sobre a Heineken como requisito do build, sem a prova; o e-mail e o `SITE_URL` duplicados; `MobileWebDemoPage.tsx` com cerca de 1.200 linhas; nenhuma CI na raiz do monorepo; o Keycloak fora do backend. A base: cerca de 515 testes no backend, 188 no web e 140 no mobile, OpenTofu/AWS, LiveKit Agents, SIP e SSE |
| H3 | Impacto | 8 | Mantém, com mais potencial e mais risco. O problema é o caminhão parado na doca, com fontes citáveis (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA: 91%; Lei 11.442). "14 de 20 motoristas esperaram mais de 5 h" e uma indústria nomeada seriam a evidência brasileira mais forte do projeto, **se verificáveis**. Ainda é validação do problema, sem piloto e sem efeito medido, então não chega a 9. Se o júri ler o dado como inflado, cai para **6 ou 7** |
| H4 | Comunicação (apresentação na final) | 6 | Mantém, e *precisa de humano*: não vi o ensaio. Com a demo ao vivo, os números do deck iguais aos do site e um fecho com resultado e pedido, vai a **7** |
| | **Total** | **28/40** | Passa dos 20, que já não contam na final. Vai de **26** (a Heineken lida como inflada e a voz cai no palco) a **30** (voz ao vivo e prova verificável). No desempate, H1 vem primeiro |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| — | Fraude ou prompt injection (final) | **RISCO** | Não há texto escondido nem instrução para robô: o fallback é visível e repete a página. O risco é a afirmação não comprovada sobre a Heineken e o salto de 2 para 20 respostas no histórico |
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Os primeiros commits são de 22/11 (backend, web e mobile) e 26/11 (keycloak). O monorepo importou o histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI de 21-22/11 está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork. O monorepo responde ao `ls-remote` anônimo (`a22bfba`) |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK, com RISCO baixo | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), o exemplo em `demo.py:144`, o placeholder `+5511999999999` (`dispatch.ts:62,216,292,446` e `docs/RODAR-telas/.../index.html:79`) e `rodar-logo.svg` (keycloak). Novo: o cargo e a fábrica identificam uma pessoa, e a autorização declarada não está comprovada |
| X7 | Submissão até 30/11 | OK | O time está na final |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `b3a313f`, `30ef756` e `064bcda` (13:28) estão na janela da final. Backend e mobile: 11:30 de 12/12 |
| X9 | Todos presentes na final | precisa de humano | Os quatro no local, ou justificativa aceita |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central. A dor é medida em horas e R$, não em saúde. A espera na fábrica como indicador com meta reforça o enquadramento |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS**, os mesmos de 13h13.
- X6: possíveis telefones no backend e no web e falso positivo no SVG do keycloak. Todos conferidos e fictícios. O script não pega o risco de pessoa identificável pelo cargo.
- README do keycloak: não tem seção de dependências e não separa o que é de terceiros. O README raiz do monorepo cobre as dependências, e o keycloak é protótipo fora da demo.
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, e links de demo e vídeo e declaração do simulado presentes no backend, no web e no mobile. A submissão está encerrada e o congelamento terminou.
- Checagem humana pendente: X2, X9, X10, S1, S3 a S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: o monorepo `rodarglobal/rodar@a22bfba` tem o `064bcda` que está no ar (4 arquivos conferidos por hash) |
| S4 | Demo HTTPS no ar | OK: `/home` 200 com TTFB de 106 ms. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok (`title`, H1 e primeira dobra) |
| Site: fatos com fonte citável | ok (`HOME_SOURCES`, sem mudança) |
| Site: transparência sobre o fictício e "sem piloto" | ok, mas mais fraca: a `note` perdeu "ninguém cronometrou as esperas", e o "avaliado pelo coordenador" puxa para endosso |
| Site: `llms.txt`, fallback e HTTP 200 | ok |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok, nenhum código de backend ou mobile mudou |
| Slides | não avaliado neste modo (use `/judge final`) |

## Maior retorno (até 14h30, e depois para o palco)

1. **Decidir a Heineken antes de qualquer envio, em 10 min.** Se a autorização por escrito existe: acrescentem à `validacao-campo.md` o cargo de quem autorizou, a data, o meio, quem guarda o original fora do git, o resumo agregado das 20 respostas (contagem por faixa de espera e datas) e quem aplicou o formulário, e troquem "avaliado" por "comentado". Se não existe: voltem ao texto de `30ef756` (web e monorepo no mesmo minuto). Isso protege H3 8 (pode cair a 6 ou 7) e, na final, evita −1 no V3 e o pior caso, que é a leitura de fraude. Se a prova existir, ganha a prova social com empresa nomeada que o V1 pedia.
2. **Provar a voz agora, em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz** e uma ligação real), e gravar a tela como reserva para o palco. Se aparecer `voz_indisponivel`, recarreguem o crédito do provedor (configuração, sem commit). **H1 6→7 e H4 6→7 = +2.** Leva 10 min.
3. **Rodar `/judge final` com o site e o monorepo do momento e o deck v2, e reenviar uma vez antes de 14h30** só se a geral simulada passar de 6,81 + 0,3. Antes, alinhem no deck os números do FAQ (TAM, SAM, SOM, R$ 1.200 por ano, 14 de 20) e, se for reenviar, corrijam `rodar-web/README.md:42` ("nem transcrita") no mesmo push. O último envio conta mesmo se for pior. Deck alinhado vale **H4 +1** no palco. Leva de 15 a 25 min.

## Observações

- O `064bcda` traz a primeira prova social com nome de empresa. Verdadeira e verificável, é a mudança de maior potencial do dia para o V1 e para o D7 do V3. Sem prova, é a de maior risco. Em nenhum caso é tração: "ainda sem piloto" continua correto e deve ser dito no palco.
- O TAM usa a frota total de tração, autônomos incluídos, e o SAM conta só as ETCs. É coerente com quem paga, a transportadora, mas vale uma frase no deck.
- O custo da hora parada difere entre deck (R$ 146/h) e site (R$ 226,95/h, DECOPE/NTC). Tenham pronta a resposta "usamos o mais conservador".
- O `Organization.description` do JSON-LD ainda descreve o time, e não a empresa. Não vale um push só por isso.
- Depois da final, rodem `/registrar` para web, backend e mobile.
