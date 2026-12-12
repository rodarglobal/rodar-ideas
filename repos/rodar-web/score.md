# Judge: rodar-web, 2026-12-12 13:35

Gatilho: push na main de rodar-web 010ba34 por HenryFacens. Commit avaliado: 010ba34.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`064bcda`, 16/20, 13:28) entrou um commit, de 12/12 às 13:35, dentro da janela da final:

- **`010ba34`** mexe em 3 arquivos (+7/−7), só no texto, e não traz código novo. "Avaliou o dimensionamento" vira "**mediu e avaliou** o dimensionamento", e "avaliado pelo coordenador" vira "**medido e avaliado com** o coordenador de transporte da Heineken". A troca aparece em:
  - `src/assets/locales/home.ts`, em `field.voices.industry.detail` e no FAQ "Qual é o tamanho do mercado?", em pt e en ("measured and reviewed");
  - o README, em *Por que importa*;
  - `evidence/validacao-campo.md`, na linha 1 da tabela e no título da tabela de TAM/SAM/SOM.
- Os números não mudaram: TAM de R$ 2,04 bi, SAM de R$ 121,4 mi, SOM de R$ 1,2 mi e R$ 1.200 por caminhão por ano. As contas continuam fechando.
- Segundo a mensagem do commit, a troca serve para alinhar o site ao deck.

**Conferido agora (13:35):**

- `npm ci` ok, `npm test` **188/188** e lint (Biome) limpo nos 183 arquivos.
- A produção já serve o `010ba34`. Em `/home` deu 200, TTFB de 104 ms e 24,7 kB, com "medido e avaliado" e "mediu e avaliou" no HTML. O `/llms.txt` traz o mesmo texto. O TTFB voltou a cerca de 100 ms.
- Nada de `.idea`, `.DS_Store`, `node_modules` ou `.env` no git.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- S4/S5: OK em instruções, dependências, demo HTTPS, vídeo, simulado e terceiros. Sem `.env` e sem credencial. Main em dia, e o congelamento terminou.
- X6: o RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e de `src/assets/locales/dispatch.ts:62,216,292,446`. É o placeholder E.164 `+5511999999999`, fictício: OK. O script não pega o risco de pessoa identificável pelo cargo (ver *Alertas*).

## Alertas

- **RISCO (contradição interna nova, criada por este commit): "medido" briga com o próprio repo e com a natureza da conta.**
  - Os *Limites* de `evidence/validacao-campo.md:55` dizem "São **relatos**, não medições". Agora o mesmo arquivo, o README, a home e o `llms.txt` dizem que o coordenador "mediu" o dimensionamento.
  - O TAM e o SAM são uma estimativa de escritório, feita de cima para baixo, com dados públicos: frota da ANTT, número de ETCs e premissas de 20%, 25% e 40 veículos. Ninguém de fora "mede" uma premissa do time. Um leitor duro de números, como o Nemotron no V3 ou alguém de economia no júri, lê isso como dado inflado.
  - A *Privacidade* (`validacao-campo.md:43`) continua dizendo "nenhuma resposta é apoio ou endosso". "Medido e avaliado com" soa ainda mais como endosso que o "avaliado pelo" de antes.
  - Pela régua do V3, a contradição interna custa −1 cada.

  O commit piora o problema que o score anterior pedia para resolver. Se o deck diz "medido", a correção certa é no deck, não no site. Sugestão para os dois: "estimativa nossa, com premissas revisadas com o coordenador de transporte da Heineken".
- **RISCO (credibilidade, segue do score anterior): a afirmação sobre a Heineken ainda não tem prova verificável no repo.**
  - Faltam o registro da "autorização por escrito", com cargo, data e meio, e o resumo anonimizado das 20 respostas.
  - O `git log -p` mostra que, em 17 minutos, a mesma fonte foi de "Opinião pessoal, não fala pela empresa", com 2 respostas (`30ef756`), para "autorizada", com 20 respostas (`064bcda`). Agora ela também "mediu" o dimensionamento (`010ba34`).
  - Três escaladas da mesma afirmação em 25 minutos no dia da final é o padrão que um Devin ou um jurado desconfiado aponta como dado inflado. No limite, isso é lido como fraude, que desclassifica.
- **RISCO (X6, baixo):** "Coordenador de transporte da Heineken, fábrica de Itu" identifica uma pessoa pelo cargo. Só a autorização declarada, ainda não comprovada, sustenta o OK.
- **Precisa de humano (V2, aderência):** levar `b3a313f`, `30ef756`, `064bcda` e `010ba34` ao `rodar-web/` do monorepo `rodarglobal/rodar` antes de gastar um crédito. O link ao vivo já mostra "medido e avaliado". Não conferi o monorepo daqui (modo repositório).
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20) e registra 186/186. Faltam quatro commits (`b3a313f`, `30ef756`, `064bcda` e `010ba34`), e a suíte já tem 188 testes. Quem corrige é o time, com `/registrar rodar-web`.
- **Pontos fortes conferidos, nenhuma regressão de código:**
  - proposta de valor no `title`, no H1 e na primeira dobra;
  - fontes (`HOME_SOURCES`);
  - "Ainda não há piloto" e "validação do problema, não uso do produto" continuam no texto;
  - `/llms.txt` (200, Markdown) e fallback visível;
  - HTTP 200 abaixo de 600 ms;
  - testes e CI.

  A **transparência sobre o que é estimativa** (ponto forte "separa real de estimativa") ficou mais fraca: o dimensionamento, que é estimativa nossa, agora aparece como "medido". É uma regressão leve de credibilidade, não de código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | O funcionamento não muda: o `010ba34` só troca 7 linhas de texto, e a produção serve o commit com 200 em `/home` e `/llms.txt` (104 ms). Segue sem registro de um tour completo com voz e ligação real na URL pública, e por isso não chega a 9. |
| H2 | Implementação técnica | 8 | O texto sai de uma fonte só (`home.ts`) para a página, o fallback e o `llms.txt`, e os 188 testes passam. A suíte não pega a nova contradição de conteúdo ("medido" contra "não medições"), e nem é papel dela. As fraquezas do score anterior seguem: e-mail e `SITE` duplicados, títulos das rotas escritos à mão em `staticRoutePages`, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas e chunks acima de 500 kB. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **16/20** | Igual ao anterior. O commit não toca no que H1 e H2 medem. O efeito dele, provavelmente negativo, cai no V1 e no V3 do projeto. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026 |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | RISCO | Os placeholders E.164 são fictícios: OK. O risco é o cargo e a fábrica que identificam uma pessoa, com a autorização declarada mas não comprovada |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `010ba34` é de 13:35 BRT, dentro da janela da final |
| — | Fraude ou prompt injection | RISCO | Não há texto escondido nem instrução para robô. A escalada "opinião pessoal" → "autorizada" → "mediu" em 25 minutos, sem prova, pode ser lida como dado inflado |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | Seção *O que é simulado* sem mudança |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app` com 200 |
| S5 | Link do vídeo no README | OK | YouTube, sem mudança |

## Maior retorno (até 14h30)

1. **Trocar "medido e avaliado com" por "estimativa nossa, com premissas revisadas com o coordenador de transporte da Heineken", no site e no deck.** São 7 linhas e cerca de 10 min. No repo, mexe em `home.ts` (pt e en, 2 pontos cada), no README e em `validacao-campo.md`. Fecha a contradição com "não medições" e com "nenhuma resposta é endosso", e devolve o ponto forte "separa real de estimativa". Ganho no repo: 0. No projeto, evita −1 no V3 por contradição e protege o V1 (transparência).
2. **Tornar a Heineken verificável, ou recuar ao texto de `30ef756`, antes de gastar um crédito.** Leva cerca de 10 min, só em `validacao-campo.md`:
   - quem autorizou (o cargo), a data e o meio, e quem guarda o original fora do git;
   - o resumo agregado e anonimizado das 20 respostas;
   - quem aplicou o formulário;
   - por que as linhas 4 e 5, granel e carga seca, entram na pesquisa da fábrica.

   É o que separa "prova social com empresa nomeada" (+0,5 a +1 no V1 e no D7) de "dado inflado" (−1, ou desclassificação no pior caso).
3. **Sincronizar os 4 commits no `rodar-web/` do monorepo enviado e conferir que o diff é vazio.** Leva 5 min e evita de −0,5 a −1 no V2 por aderência. Depois do envio, parem de mexer no link ao vivo. O tour completo com voz e ligação real na URL pública, gravado em vídeo, segue como **H1 8→9 = +1** se sobrar tempo (10 min, sem commit).

## Observações

- A mensagem do commit diz "como no deck". Se o deck diz que o coordenador "mediu" o mercado, o problema está no deck também, e o V3 vai ler os dois juntos.
- "Medido e avaliado com" é ambíguo: pode querer dizer que o time fez a conta junto com ele. Mesmo nessa leitura, "medido" não serve para uma estimativa de cima para baixo com premissas percentuais.
- As observações do score anterior seguem valendo: o TAM inclui autônomos e o SAM conta só ETCs, o `Organization.description` do JSON-LD descreve o time e não a empresa, e o uso da marca de terceiro é responsabilidade do time.
