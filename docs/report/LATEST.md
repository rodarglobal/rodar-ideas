# Judge: RODAR (projeto, final presencial), 2026-12-12 13:57

Gatilho: push na main de rodar-web 58262ce por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend c970cbd, rodar-web 58262ce, rodar-mobile 10e2dfa, rodar-keycloak b9b5639.

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (afirmação sobre a Heineken sem prova, agora menor; X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · Regressões: nenhuma (a leve de 13h37 foi desfeita)

**Comparação com o relatório anterior** ([judge-20261212-1337](judge-20261212-1337.md), 28/40): a nota fica igual e o risco cai. Entrou um commit no `rodar-web`, `58262ce` (13:55, 3 arquivos, +7/−7), só de texto:
- "mediu e avaliou o dimensionamento" vira "**revisou e avaliou as premissas** do dimensionamento" (README, `evidence/validacao-campo.md`, `home.ts` pt/en);
- o FAQ de mercado agora separa premissa (20% em SP, 25% elegíveis, 40 veículos) de dado público (ANTT);
- os números não mudaram (TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi).

O backend, o mobile e o keycloak não mudaram.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (13:55, `58262ce`): **16/20** (H1 8, H2 8), feito sobre o HEAD. Aceito.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`): anterior ao HEAD `c970cbd`, mas desde lá só mudaram README, `.idea` e `.gitignore`. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (30/11, `647743f`): anterior ao HEAD `10e2dfa`, só mudaram o link do vídeo, `.idea`, um `.pyc` e `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não tem score próprio. Mantenho a estimativa de **10/20**.

**Conferido às 13h57 (−03):**
- `/home`: 200, TTFB 170 ms, 24.772 B. O HTML tem "revisou e avaliou as premissas" (1x), "não medições" (1x) e "Ainda não há piloto" (1x). Não tem "medido e avaliado" nem "mediu e avaliou". O `/llms.txt` tem o texto novo.
- Monorepo enviado `rodarglobal/rodar`: HEAD `5ae3a1f`. Os SHA-1 de `rodar-web/README.md`, `evidence/validacao-campo.md` e `src/assets/locales/home.ts` são iguais aos do `58262ce`. **Código enviado e site no ar batem.**
- A voz não foi testada.

## Alertas

- **RISCO (fraude ou dado inflado), menor que às 13h37: a Heineken segue sem prova no repo.** O texto recuou para "revisou e avaliou as premissas", e a contradição com "relatos, não medições" foi fechada. Mas o `git log -p` público mostra quatro versões da mesma afirmação em 45 min (`30ef756` "opinião pessoal", 2 respostas → `064bcda` "autorizada", 20 respostas → `010ba34` "mediu" → `58262ce` "revisou as premissas"). Faltam no `validacao-campo.md` o registro da autorização (cargo de quem autorizou, data, meio, quem guarda o original) e o resumo agregado das 20 respostas. **Daqui até o envio, não mexam mais nesse texto, a não ser para registrar a prova.**
- **Contradição de privacidade no mesmo arquivo:** `evidence/validacao-campo.md:9` diz "não citamos as empresas nem as pessoas… Não guardamos nome, telefone nem cargo", e a seção da linha 43 cita a Heineken, a fábrica de Itu e o cargo. A linha 9 vale para as conversas de novembro, mas está escrita como regra geral. Correção de 2 min: "Nas conversas de novembro, não citamos…".
- **"Avaliadas com" ainda soa como aval**, contra "nenhuma resposta é apoio ou endosso" (linha 43). É leve. "Revisadas com" já basta.
- **Deck:** a mensagem do `010ba34` dizia "como no deck". Se o deck ainda diz "medido", a contradição site × deck continua e custa −1 no V3. Confiram o deck.
- **RISCO (X6, baixo):** "coordenador de transporte da Heineken, fábrica de Itu" identifica uma pessoa pelo cargo. O OK depende da autorização declarada e não comprovada.
- **RISCO, X1 (histórico importado):** o monorepo veio por `git subtree`, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) presentes, ou justificativa aceita. O `HACKATHON.md:75` registra **3 pessoas presentes**. Se for isso, a justificativa da quarta tem de estar aceita pela organização.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios públicos até 15/12.
- **Precisa de humano, H1:** a voz, o diferencial do pitch, não tem sessão real registrada desde 30/11.
- **A simulação do `/judge final` está velha:** a de 12h35 (7,91) avaliou o site em `b3a313f`. Desde lá entraram `30ef756`, `064bcda`, `010ba34` e `58262ce`. Faltam 33 min para 14h30.
- **Ainda vale:** `rodar-web/README.md:42` diz que a fala na ligação da demo "não é gravada nem transcrita", e o backend transcreve no canal `fala_demo`.
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20, 186/186). Faltam `b3a313f`, `30ef756`, `064bcda`, `010ba34` e `58262ce`, e a suíte tem 188 testes. Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só README e `.idea`) |
| rodar-web | 58262ce | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito às 13h55 sobre o HEAD) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só o vídeo e `.idea`/`.pyc`) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém, e *precisa de humano*. O caminho em texto está no ar ponta a ponta: `/home` 200 em 170 ms, painel DEMO com R$ 525, tour do app e OCOREN. O `58262ce` só troca texto. A voz segue sem sessão real desde 30/11. Com voz e ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Mantém. Texto de uma fonte só (`home.ts`) para página, fallback e `llms.txt`: a troca chegou aos três sem tocar em código. 188/188 testes e lint limpo (score do repo). O monorepo `5ae3a1f` bate por hash. Contra: nenhuma CI na raiz do monorepo, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas, e-mail e `SITE_URL` duplicados, Keycloak fora do backend. Base: cerca de 515 testes no backend, 188 no web e 140 no mobile, OpenTofu/AWS, LiveKit Agents, SIP e SSE |
| H3 | Impacto | 8 | Mantém, com menos risco. Caminhão parado na doca com fontes citáveis (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA: 91%; Lei 11.442). "Premissas revisadas" é honesto: separa o dado público (ANTT) da premissa do time. Sem piloto nem efeito medido, e com a Heineken sem prova, não chega a 9 |
| H4 | Comunicação (apresentação na final) | 6 | Mantém, *precisa de humano*. Com demo ao vivo, deck e site com os mesmos números **e as mesmas palavras** ("premissas revisadas", não "medido") e fecho com o resultado e o pedido, vai a **7** |
| | **Total** | **28/40** | Passa dos 20, que já não contam na final. Faixa: **27** (voz caindo no palco) a **30** (voz ao vivo e prova verificável). Desempate: H1 primeiro |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| — | Fraude ou prompt injection (final) | **RISCO** (menor) | Não há texto escondido nem instrução para robô (fallback visível). O "medido" saiu. Resta a afirmação sem prova, com quatro versões no histórico público |
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak). O monorepo tem histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI, de 21-22/11, está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork. O monorepo clona anônimo (`5ae3a1f`) |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK, com RISCO baixo | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+55119000000xx` e `+5519900000002` (seed, `.env.example`, `settings.py`, `demo.py`), o placeholder `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas/.../index.html:79`) e `rodar-logo.svg` (keycloak). Fora do script: o cargo e a fábrica identificam uma pessoa |
| X7 | Submissão até 30/11 | OK | Finalista |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `58262ce` (13:55) está na janela da final. Backend e mobile: 11:30 de 12/12 |
| X9 | Todos presentes na final | precisa de humano | `HACKATHON.md:75`: 4 credenciados e 3 presentes. Precisa de justificativa aceita |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central, em horas e R$ |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS**, os mesmos de 13h37.
- X6: os telefones do backend e do web são fictícios, e o do SVG do keycloak é falso positivo.
- O README do keycloak não tem seção de dependências nem separa terceiros. O README raiz do monorepo cobre, e o keycloak é um protótipo fora da demo.
- OK: X1, X3 e X4 nos quatro repos. Nenhum `.env` nem credencial versionados, e a main está em dia. Backend, web e mobile têm links de demo e vídeo e declaram o que é simulado. A submissão está encerrada e o congelamento terminou.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, é finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: o monorepo `rodarglobal/rodar@5ae3a1f` tem o `58262ce` que está no ar (3 arquivos conferidos por hash) |
| S4 | Demo HTTPS no ar | OK: `/home` 200, TTFB 170 ms. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok |
| Site: fatos com fonte citável | ok (`HOME_SOURCES` não mudou) |
| Site: transparência sobre o fictício e "sem piloto" | ok ("Ainda não há piloto" e "não medições" no HTML). A REGRESSÃO leve de 13h37 em "separa real de estimativa" foi **desfeita** |
| Site: `llms.txt`, fallback e HTTP 200 | ok |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok, nenhum código mudou |
| Slides | não avaliado neste modo (use `/judge final`) |

## Maior retorno (até 14h30, restam 33 min, e depois para o palco)

1. **Rodar `/judge final` agora, com o site e o monorepo do momento (`58262ce` / `5ae3a1f`) e o deck, e reenviar uma vez antes de 14h30** só se a geral simulada passar de 6,81 + 0,3. A simulação de 12h35 (7,91) sugere que passa, mas é de quatro commits atrás. O último envio conta mesmo se for pior. Depois do envio, nenhum push. 15-20 min.
2. **Antes desse envio, um último push de texto (5 min, no web e no monorepo no mesmo minuto), ou nenhum:** a linha 9 do `validacao-campo.md` passa a "Nas conversas de novembro, não citamos…", "revisadas e avaliadas com" vira "revisadas com", e o `README.md:42` deixa de dizer "nem transcrita". No deck, trocar qualquer "medido" por "premissas revisadas". Evita −1 no V3 por contradição e protege o H3 8. Se não houver tempo, não mexam: o estado atual já está coerente no site.
3. **Provar a voz em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz** e uma ligação real) e gravar a tela como reserva para o palco. Se aparecer `voz_indisponivel`, recarregar o crédito do provedor (é configuração, não commit). **H1 6→7 e H4 6→7 = +2.** 10 min, e pode ser feito depois das 14h30, até o pitch.

## Observações

- O recuo de "medido" para "premissas revisadas" melhora uma fraqueza sem quebrar um ponto forte. Esta mudança, sim, ajuda.
- Quatro commits sobre a mesma afirmação em 45 min mostram um texto ajustado para o júri, e não para o fato. A regra daqui em diante é uma versão só, igual no site, no `llms.txt`, no README, em `evidence/` e no deck.
- O TAM usa a frota total de tração, autônomos incluídos, e o SAM conta só ETCs. É coerente com quem paga, mas vale uma frase no deck.
- Custo da hora parada: o deck usa R$ 146/h e o site, R$ 226,95/h (DECOPE/NTC). Resposta pronta: "usamos o mais conservador".
- Depois da final, rodem `/registrar` para web, backend e mobile.
