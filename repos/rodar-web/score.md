# Judge: rodar-web, 2026-12-12 13:55

Gatilho: push na main de rodar-web 58262ce por HenryFacens. Commit avaliado: 58262ce.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`010ba34`, 16/20, 13:35) entrou um commit, de 12/12 às 13:55, dentro da janela da final:

- **`58262ce`** mexe nos mesmos 3 arquivos (+7/−7), só no texto, sem código novo. Ele aplica a correção nº 1 do score anterior:
  - "mediu e avaliou o dimensionamento" vira "**revisou e avaliou as premissas** do dimensionamento" no README, em `evidence/validacao-campo.md` (linha 1 da tabela e título da tabela de TAM/SAM/SOM) e em `src/assets/locales/home.ts` (`field.voices.industry.detail`, pt e en);
  - o FAQ "Qual é o tamanho do mercado?" agora diz "Os filtros e a frota média são premissas revisadas e avaliadas com o coordenador de transporte da Heineken" (en: "assumptions reviewed and assessed"). Isso diz com precisão o que é premissa (20% em SP, 25% elegíveis, 40 veículos) e o que é dado público (ANTT).
- Os números não mudaram: TAM de R$ 2,04 bi, SAM de R$ 121,4 mi, SOM de R$ 1,2 mi e R$ 1.200 por caminhão por ano. As contas continuam fechando.

**Conferido agora (13:55):**

- `npm ci` ok, `npm test` **188/188** e lint (Biome) limpo nos 183 arquivos.
- A produção já serve o `58262ce`. Em `/home` deu 200, TTFB de 194 ms e 24,8 kB. O HTML traz "revisou e avaliou as premissas" e nenhum "mediu e avaliou". O `/llms.txt` traz o texto novo (2 ocorrências).
- `grep` por "medido", "mediu" e "measured" em `src/`, README e `evidence/`: zero ocorrências fora de classes CSS (`font-medium`). A contradição com "São **relatos**, não medições" (`validacao-campo.md:55`) está fechada.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1, X3 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- S4/S5: OK em instruções, dependências, demo HTTPS, vídeo, simulado e terceiros. Sem `.env` e sem credencial. Main em dia, e o congelamento terminou.
- X6: o RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e de `src/assets/locales/dispatch.ts:62,216,292,446`. É o placeholder E.164 `+5511999999999`, fictício: OK. O script não pega o risco de pessoa identificável pelo cargo (ver *Alertas*).

## Alertas

- **Resolvido neste commit: a contradição "medido" × "não medições".** A transparência sobre o que é estimativa (ponto forte "separa real de estimativa") volta ao nível de antes do `010ba34`. **Se o deck ainda diz "medido", o conserto tem de ir para o deck também**: o commit anterior dizia "como no deck", e o V3 lê site e deck juntos.
- **RISCO (contradição interna que sobrou, no mesmo arquivo): `evidence/validacao-campo.md`.**
  - A linha 9, em *Como foi*, diz "**não citamos as empresas nem as pessoas**… Não guardamos nome, telefone **nem cargo**". A linha 43 cita a empresa (Heineken), a fábrica (Itu) e o cargo (coordenador de transporte).
  - A linha 9 vale para as conversas de novembro, mas está escrita como regra geral do registro. Um leitor apressado vê duas regras de privacidade opostas na mesma página. A correção leva 2 min: "Nas conversas de novembro, não citamos…" e uma remissão à *Privacidade* da linha 43.
  - "Premissas revisadas e **avaliadas** com" ainda soa um pouco como aval, contra "nenhuma resposta é apoio ou endosso" (linha 43). É leve. "Revisadas com" já basta.
- **RISCO (credibilidade, segue do score anterior): a Heineken ainda não tem prova verificável no repo.**
  - Faltam o registro da "autorização por escrito" (cargo de quem autorizou, data e meio) e o resumo anonimizado das 20 respostas.
  - O `git log -p` mostra a mesma fonte indo de "Opinião pessoal, não fala pela empresa", com 2 respostas (`30ef756`), para "autorizada", com 20 respostas (`064bcda`). Depois ela "mediu" (`010ba34`) e agora "revisou as premissas" (`58262ce`). O recuo no texto é bom. Mas são quatro versões da mesma afirmação em 45 minutos no dia da final, e o histórico é público: um Devin que lê o `git log` vê a oscilação.
- **RISCO (X6, baixo):** "Coordenador de transporte da Heineken, fábrica de Itu" identifica uma pessoa pelo cargo. Só a autorização declarada, ainda não comprovada, sustenta o OK.
- **Precisa de humano (V2, aderência):** levar `b3a313f`, `30ef756`, `064bcda`, `010ba34` e `58262ce` ao `rodar-web/` do monorepo `rodarglobal/rodar` antes de gastar um crédito. O link ao vivo já mostra "revisou e avaliou as premissas". Não conferi o monorepo daqui (modo repositório).
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `bbcdbe5`/`5713b0f` (12h) e registra 186/186. Faltam cinco commits (`b3a313f`, `30ef756`, `064bcda`, `010ba34` e `58262ce`), e a suíte já tem 188 testes. Quem corrige é o time, com `/registrar rodar-web`.
- **Pontos fortes conferidos, nenhuma regressão:**
  - proposta de valor no `title`, no H1 e na primeira dobra;
  - fontes (`HOME_SOURCES`);
  - "Ainda não há piloto" e "validação do problema, não uso do produto" continuam no texto;
  - `/llms.txt` (200, Markdown) e fallback visível;
  - HTTP 200 abaixo de 600 ms;
  - testes e CI.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | O funcionamento não muda: o `58262ce` só troca 7 linhas de texto, e a produção serve o commit com 200 em `/home` e `/llms.txt` (194 ms). Segue sem registro de um tour completo com voz e ligação real na URL pública desde 29/11 (a voz estava sem crédito em 30/11, segundo o STATUS), e por isso não chega a 9. |
| H2 | Implementação técnica | 8 | O texto sai de uma fonte só (`home.ts`) para a página, o fallback e o `llms.txt`, e a troca chegou aos três sem tocar em código. Os 188 testes passam e o lint está limpo. As fraquezas do score anterior seguem: e-mail e `SITE` duplicados, títulos das rotas escritos à mão em `staticRoutePages`, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas e chunks acima de 500 kB. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **16/20** | Igual ao anterior. O commit não toca no que H1 e H2 medem. O efeito dele é positivo e cai no V1 (transparência) e no V3 (uma contradição a menos), no projeto. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026 |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | RISCO | Os placeholders E.164 são fictícios: OK. O risco é o cargo e a fábrica que identificam uma pessoa, com a autorização declarada mas não comprovada |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `58262ce` é de 13:55 BRT, dentro da janela da final |
| — | Fraude ou prompt injection | RISCO (menor que antes) | Não há texto escondido nem instrução para robô. O "medido" saiu, mas a afirmação sobre a Heineken segue sem prova no repo e oscilou quatro vezes no histórico público |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | Seção *O que é simulado* sem mudança |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app` com 200 |
| S5 | Link do vídeo no README | OK | YouTube, sem mudança |

## Maior retorno (até 14h30, restam cerca de 35 min)

1. **Sincronizar os 5 commits no `rodar-web/` do monorepo enviado, conferir o diff vazio e parar de mexer no link ao vivo.** Leva 5 min. Evita de −0,5 a −1 no V2 por aderência (o site mostra um texto que o repositório enviado não tem). Ganho no repo: 0. É a ação de maior retorno agora, porque o prazo é 14h30.
2. **Conferir o deck: se ele diz "medido", trocar por "premissas revisadas com o coordenador de transporte da Heineken".** Leva 5 min, sem código. Fecha a contradição site × deck que o `010ba34` disse existir ("como no deck"). Evita −1 no V3 por contradição interna.
3. **Fechar a contradição de privacidade de `validacao-campo.md` (linha 9 × linha 43) e registrar a autorização (cargo de quem autorizou, data, meio, resumo agregado das 20 respostas).** Leva cerca de 10 min, só texto. É o que separa "prova social com empresa nomeada" (+0,5 a +1 no V1 e no D7) de "dado inflado". Se não houver tempo para as duas coisas, faça só a linha 9 (2 min). O tour completo com voz e ligação real na URL pública, gravado, segue como **H1 8→9 = +1**, mas não cabe com segurança antes das 14h30.

## Observações

- O recuo de "medido" para "premissas revisadas" é o tipo de mudança que melhora uma fraqueza sem quebrar ponto forte. Esta, sim, sobe a nota do projeto.
- Quatro commits de texto sobre a mesma afirmação em 45 minutos é sinal de que o texto está sendo ajustado para o júri, e não para o fato. Daqui até o envio, a regra deve ser uma versão só, igual no site, no `llms.txt`, no README, em `evidence/` e no deck.
- As observações dos scores anteriores seguem valendo: o TAM inclui autônomos e o SAM conta só ETCs, o `Organization.description` do JSON-LD descreve o time e não a empresa, e o uso da marca de terceiro é responsabilidade do time.
