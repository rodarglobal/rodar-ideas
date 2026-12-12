# Judge: rodar-web, 2026-12-12 13:28

Gatilho: push na main de rodar-web 064bcda por HenryFacens. Commit avaliado: 064bcda.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`30ef756`, 16/20, 13:11) entrou um commit, de 12/12 às 13:28 e dentro da janela da final:

- **`064bcda`** (4 arquivos, +38/−25) só mexe em texto e num teste. Não há código novo.
  - **A indústria ganha nome.** O "profissional de logística de uma grande fabricante de bebidas" passa a ser o "Coordenador de transporte da Heineken, fábrica de Itu (SP) · citação autorizada por escrito". A mudança aparece em `home.ts` (`field.voices.industry`, pt e en), no README (*Por que importa*) e em `evidence/validacao-campo.md`, na linha 1 e na seção *Privacidade*.
  - **O formulário dos motoristas vai de 2 para 20 respostas.** Agora diz "14 dos 20 (70%) esperaram mais de 5 horas", numa "pesquisa interna na fábrica da Heineken em Itu" feita em novembro e dezembro de 2026. A tabela também diz que as linhas 4 e 5 são duas dessas respostas.
  - **O FAQ ganha o TAM, o SAM e o SOM com a conta** (`home.ts:279`, pt e en), "avaliado pelo coordenador de transporte da Heineken". Conferi as contas e todas fecham: 1,7 mi × R$ 1.200 = R$ 2,04 bi; 50,6 mil × 20% × 25% × 40 = 101,2 mil veículos, que dão R$ 121,4 mi; 20 × 50 × R$ 1.200 = R$ 1,2 mi. Os R$ 1.200 por ano equivalem aos R$ 100 por mês do `Offer` no JSON-LD, sem contradição de preço.
  - **`tests/home.test.mjs`** troca a asserção "fabricante de bebidas" por três novas: "Coordenador de transporte da Heineken", "14 dos 20 motoristas" e "SAM de R$ 121,4 mi".

**Conferido agora (13:28):**

- `npm ci` ok, `npm test` **188/188** e `npm run lint` limpo (183 arquivos).
- A produção já serve o `064bcda`. Em `/home` deu 200, TTFB de 297 ms e 24,7 kB, com "Heineken" no HTML e no fallback. Em `/llms.txt` deu 200, 275 ms e 16,9 kB, com 6 menções. Não sobrou "fabricante de bebidas" em nenhum dos dois. O TTFB subiu de cerca de 100 ms para cerca de 300 ms nesta leitura, o que é provavelmente cache frio logo após o deploy e continua abaixo de 600 ms.
- Nada de `.idea`, `.DS_Store`, `node_modules` ou `.env` no git.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- X1 e X4: OK. O repo é público, não é fork, tem LICENSE e o primeiro commit é de 22/11/2026.
- README: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros. Sem `.env` e sem credencial. Main em dia, e o congelamento terminou.
- X6: o RISCO vem de `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e de `src/assets/locales/dispatch.ts:62,216,292,446`. É o placeholder E.164 `+5511999999999`, portanto fictício: OK. O script não pega o risco novo descrito abaixo, que é de pessoa identificável por cargo, não de CPF ou telefone.

## Alertas

- **RISCO (credibilidade e possível fraude aos olhos do júri): "avaliados com a Heineken" é uma afirmação que nada no repo comprova.** O repo não traz nenhuma prova da "citação autorizada por escrito" nem da pesquisa de 20 respostas: nem o export anonimizado do formulário, nem o texto da autorização, nem quem a assinou ou em que data. O próprio histórico do git trabalha contra:
  - em `30ef756`, uma hora antes, `validacao-campo.md:24` dizia "Opinião pessoal, não fala pela empresa", e a linha 48 dizia "O formulário teve 2 respostas";
  - em `064bcda`, às 13:28 do dia da final, a mesma pessoa passa a falar com autorização da empresa, e as respostas passam a ser 20, de "nov. e dez." Um Devin que leia o `git log -p` vê o salto de 2 para 20 em 17 minutos;
  - as linhas 4 e 5, um autônomo de granel e grãos (25/11) e um agregado de carga seca (30/11), agora seriam "duas das respostas" da fábrica de bebidas, embora antes fossem respostas soltas do formulário do time. Isso é pouco plausível sem explicação;
  - "pesquisa interna na fábrica" e "nosso formulário" aparecem no mesmo parágrafo (`home.ts`, `drivers.detail`), e fica ambíguo quem aplicou a pesquisa.

  Se os jurados virtuais (V1, V3) ou o júri humano tratarem a afirmação como inflada, ela vira "dado fictício apresentado como real", que pesa contra e, no limite, pode ser lida como fraude, que desclassifica. Se a autorização existe, guardem a prova fora do git e deixem no repo um registro verificável (veja *Maior retorno*, item 1). Se não existe por escrito, voltem ao texto de `30ef756` antes de qualquer envio.
- **RISCO (X6, baixo): pessoa identificável pelo cargo.** "Coordenador de transporte da Heineken, fábrica de Itu" aponta para uma pessoa específica, ainda que sem nome. A autorização declarada cobre o caso, mas é ela que sustenta o OK de X6, e não está comprovada.
- **Contradição interna nova (V3 e palco):** o FAQ diz "O dimensionamento foi avaliado pelo coordenador de transporte da Heineken", o que soa como endosso. Já `validacao-campo.md`, na seção *Privacidade*, diz "nenhuma resposta é apoio ou endosso". Escolham um dos dois. Sugestão: "comentou o dimensionamento", sem "avaliou", ou digam o que ele disse.
- **Precisa de humano (V2, aderência): levar `b3a313f`, `30ef756` e `064bcda` ao `rodar-web/` do monorepo `rodarglobal/rodar` antes de gastar um crédito.** O link ao vivo já mostra a Heineken e o TAM/SAM/SOM. Se o monorepo enviado não tiver esses textos, o Devin desconta aderência. O modo repositório não abre o monorepo, então não conferi daqui.
- **Confiram o deck:** os números do FAQ (TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi, R$ 1.200 por caminhão por ano) e os "14 de 20 / 70%" precisam ser os mesmos dos slides. Número diferente entre site e slides é contradição para o V3.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20) e registra "186/186 unit". Faltam `b3a313f`, `30ef756` e `064bcda`, e a suíte já tem 188 testes. Quem corrige é o time, com `/registrar rodar-web`.
- **Pontos fortes conferidos, nenhuma regressão:**
  - proposta de valor no `title`, no H1 e na primeira dobra;
  - fontes (`HOME_SOURCES`);
  - transparência: "validação do problema, não uso do produto" e "Ainda não há piloto" continuam na `note`;
  - `/llms.txt` (200, Markdown) e fallback visível;
  - HTTP 200 abaixo de 600 ms;
  - testes e CI.

  Um detalhe da transparência ficou mais fraco: a `note` perdeu "ninguém cronometrou as esperas". Os *Limites* de `validacao-campo.md` ainda dizem que são relatos, não medições.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Nada muda no funcionamento: o `064bcda` só altera texto, e a produção serve o commit com 200 em `/home` e `/llms.txt`. Segue sem registro de um tour completo com voz e ligação real na URL pública, e por isso não chega a 9. |
| H2 | Implementação técnica | 8 | O texto novo passa pela mesma fonte (`home.ts`) para a página, o fallback e o `llms.txt`, e o teste agora garante a presença dos três fatos novos. As fraquezas são as do score anterior: o e-mail e o `SITE` estão duplicados, os títulos das rotas estão escritos à mão em `staticRoutePages`, `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas e há chunks acima de 500 kB. O teste fixa a afirmação sobre a Heineken como requisito do build, mas sem a prova: se ela tiver de sair, o teste precisa sair junto. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. A prova social com nome de empresa subiria H3 e V1, mas só se for verificável. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. |
| | **Total do repo** | **16/20** | Igual ao anterior. O ganho possível é no V1 e no V3, como prova social e mercado, e não é critério de repo. O risco, por outro lado, atinge o projeto inteiro. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README declara a origem AvisAI em 21 e 22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real de terceiros | RISCO | Os placeholders E.164 estão OK. O risco novo é o cargo e a fábrica que identificam uma pessoa, com a autorização "por escrito" declarada mas não comprovada no repo |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `064bcda` é de 13:28 BRT, dentro da janela da final |
| — | Fraude ou prompt injection | RISCO | Não há texto escondido nem instrução para robô. A afirmação não comprovada "avaliado com a Heineken" e o salto de 2 para 20 respostas no histórico podem ser lidos como dado inflado |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | Seção *O que é simulado* sem mudança |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Vercel com 200 |
| S5 | Link do vídeo no README | OK | YouTube, sem mudança |

## Maior retorno (até 14h30)

1. **Tornar a afirmação sobre a Heineken verificável, ou recuar ao texto de `30ef756`, antes de qualquer envio.** Leva cerca de 10 min. Basta acrescentar a `validacao-campo.md`:
   - quem deu a autorização (o cargo), a data e o meio (e-mail ou mensagem), e quem guarda o original, fora do git;
   - o resumo agregado e anonimizado das 20 respostas: a contagem por faixa de espera e as datas, sem nome nem telefone;
   - quem aplicou o formulário na fábrica;
   - por que respostas de granel e de carga seca entram numa pesquisa da fábrica.

   Troquem também "avaliado pelo coordenador" por "comentado pelo coordenador", para casar com "nenhuma resposta é endosso". Isso evita o pior caso: dado tratado como fictício pelo V3 e pelo júri humano, ou suspeita de fraude. Ganho no repo: 0. Protege o V1, que ganha prova social com empresa nomeada, e o V3 (D3 e D7), em cerca de +0,5 a +1 cada, ou −1 se for lido como inflado.
2. **Sincronizar `b3a313f`, `30ef756` e `064bcda` no `rodar-web/` do monorepo enviado e conferir que o diff é vazio.** Leva 5 min. Evita de −0,5 a −1 no V2 por aderência.
3. **Fazer, em aba anônima na URL pública, um tour completo em "Começar com voz" com ligação real, gravando a tela.** Leva 10 min e não precisa de commit. **H1 8→9 = +1.** Depois do envio, parem de mexer no link ao vivo.

## Observações

- O commit traz a primeira prova social com nome de empresa, que é exatamente o que o V1 pedia ("cliente, piloto, depoimento com nome e cargo"). Se for verdadeira e verificável, é a mudança de maior potencial do dia para o V1 e para o D7 do V3, mas continua sendo validação do problema, não tração: "ainda sem piloto" segue correto.
- O uso de marca de terceiro na landing é responsabilidade do time. Sem a autorização, além do risco no júri, há o risco jurídico.
- O TAM usa a frota total de tração, autônomos incluídos, mas o SAM conta só as ETCs. Isso é coerente com quem paga, a transportadora, mas vale uma frase no deck explicando por que o autônomo sai do SAM.
- O `Organization.description` do JSON-LD ainda descreve o time, não a empresa. O sitemap segue com `/home` e `/llms.txt`.
