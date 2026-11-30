# Judge: rodar-backend, 2026-11-30 08:33

Gatilho: push na main de rodar-backend 617bcd6 por HenryFacens. Commit avaliado: 617bcd6.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~15h26 para 30/11 23h59 · Variação: **-1** (era 17/20 em `51ae3c5`)

Desde a rodada anterior (`51ae3c5`) entraram 2 commits: `1ac98d2` fix(voz) e o merge `617bcd6`. O diff mexe em 3 arquivos: `backend/app/voice_agent.py` (+86/-14), `backend/tests/test_voice_agent.py` (+75, 4 testes novos) e uma linha do README (`/demo/tour`).

- **O que entrou:** quando a sessão de voz fecha com `CloseReason.ERROR`, o agente publica `rodar.voz_indisponivel` (`sem_credito` ou `erro`) na sala, espera 1 s e sai. Antes ele ficava mudo na sala. Isso vale para os três modos (motorista/recebedor, tour, demo ao vivo), porque todos passam a abrir a sessão por `_sessao_de_voz`. O código do provedor vem de um `logging.Filter` que lê `lk.pii.error`, com uma reserva por texto (`quota`/`credit`/`billing`).
- **O que o commit revela:** a mensagem diz "sem crédito no LiveKit Inference (429) **e na reserva OpenAI** (`credit_balance_exhausted`)". As duas fontes de voz ficaram sem saldo. A correção faz a demo **falhar com aviso** em vez de ficar muda, mas não faz a voz voltar. Por isso H1 cai.

**Conferido nesta rodada:**
- Li o diff `51ae3c5..617bcd6` completo e o README nas linhas 28, 36-44, 76-80, 448, 462 e 471.
- Às 08h33 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "51ae3c5"`**. O deploy de `617bcd6` ainda não tinha terminado (o push foi às 08h32).
- Não rodei a suíte (esta CI não tem pytest, Postgres nem `livekit`). Não abri tour nem ligação: gastariam crédito, que é justamente o que falta.

## Alertas

- **H1, principal: a voz da demo está sem crédito nas duas fontes.** O próprio `1ac98d2` registra o 429 do LiveKit Inference e o `credit_balance_exhausted` da OpenAI. Sem saldo, um jurado que abre o tour ou a demo ao vivo recebe `rodar.voz_indisponivel=sem_credito` e o agente sai. A voz é o diferencial do produto. Correção sem commit (vale também no congelamento): **recarregar a chave OpenAI ou o LiveKit Inference hoje** e pôr um alarme de gasto. *Precisa de humano.*
- **Deploy pendente:** o `/health` ainda mostra `51ae3c5`. Confirmem que `617bcd6` subiu (`sha` no `/health`) e façam **uma** sessão real depois da recarga. Nenhuma sessão de voz passou pelo gateway assinado (`9e38349` em diante) nem pelo código novo.
- **Defeito provável na detecção (H2):** `_FalhaDoProvedor` entra com `addFilter` no logger `livekit.agents`. Em Python, o filtro de um logger **não roda** para registros que chegam de loggers filhos por propagação. Se o plugin OpenAI loga em `livekit.plugins.openai` ou em `livekit.agents.<algo>`, o filtro não vê o código, e o aviso vira `erro` em vez de `sem_credito` (a reserva por texto só pega quando a mensagem cita quota/credit/billing). O teste passa porque loga direto em `livekit.agents`. O certo seria o filtro num handler, ou no logger exato que emite o erro. Também: `asyncio.create_task(avisar())` sem guardar a referência pode ser coletado antes de terminar.
- **Contra o conselho anterior:** o item 3 do *Maior retorno* pedia para congelar o código de voz. Este commit mexe nos três modos de sessão do worker no último dia, sem prova ao vivo.
- **RISCO (S5), sem mudança:** o README continua sem o link do vídeo de até 3 min (placeholder na linha 44).
- **Declaração incompleta, sem mudança:** "Serviços externos" (linhas 76-80) não cita a OpenAI GPT-Live como destino do áudio, e as linhas 28 e 62 falam só em Gemini Live. Agora o próprio README (linhas 448, 462 e 471) e a linha nova do `/demo/tour` citam a OpenAI, então a contradição ficou dentro do mesmo arquivo. `evidence/demo-ao-vivo-2026-11-29.md` continua sem link na linha 38.
- **RISCO (X6 e abuso), sem mudança:** `/demo/ligar` disca para números digitados por quem tem token de `/auth/sso`, que não pede senha. A voz de quem atende vai à OpenAI, e isso não está declarado em "Serviços externos".
- **H2, herdados:** `_ip()` confia em `X-Forwarded-For[0]`, limitador em memória, `/v1/chat/completions` sem assinatura (declarado), `chamados.monitorar` em paralelo com `loop_escalonamento`, `nao_atendida` cobrindo também "atendeu e não respondeu", 5e em 3/4.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e`/`ba5c80f` e não cita o gateway assinado, a evidência de 29/11 nem este aviso de voz indisponível. Ele também diz que a voz "depende da reserva", mas a reserva também ficou sem saldo. A contagem de testes do README (483 no backend, linha 41) não bate com os 490 do STATUS nem com os 4 testes novos. Não há item **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Cai 1 ponto. A API HTTPS está no ar (`/health` 200, banco, LLM e LiveKit), e `evidence/demo-ao-vivo-2026-11-29.md` prova duas ligações reais com doca e previsão gravadas. Mas o commit avaliado admite que as duas fontes de voz estão sem crédito, então o caminho que diferencia o produto não funciona hoje na mão do júri. O que o júri recebe agora é uma falha tratada, com aviso e saída limpa, e é isso que segura o 7. A versão no ar ainda não é a avaliada, e nenhuma sessão passou pelo HMAC. Com a recarga e uma sessão registrada em `617bcd6`, volta a 8. |
| H2 | Implementação técnica | 9 | Mantém. A mudança é pequena e bem encaixada: um ponto único (`_sessao_de_voz`) para os três modos, um atributo de sala como contrato com a tela, a limpeza do filtro no shutdown e 4 testes (sem crédito, outro erro, cota citada no texto, fechamento normal). Fica abaixo de 10 pela detecção que provavelmente não vê os loggers filhos, pela task sem referência e pelos problemas herdados (IP do cliente, limitador em memória, dois escalonamentos em paralelo). |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 05:42 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público, não é fork |
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:40`), `+5511900000001` (`seed.py:36` e `:105`), e `demo.py:128` é texto de exemplo. O risco está no comportamento: `/demo/ligar` disca para números de terceiros, e a voz vai à OpenAI sem declaração |
| X7/X8 | Prazo e congelamento | OK | main em dia. De 01/12 a 12/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada |
| Mocks e terceiros | Declarados no README | OK, com ressalva | OpenAI GPT-Live fora de "Serviços externos" e linhas 28/62 só com Gemini. Trunk SIP e `/demo/*` fora de "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200, ainda em `51ae3c5`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 3 RISCOS.**
- Deram OK: X1 (22/11), X4, X3, X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `settings.py:40` e `seed.py:36/105`, mais o exemplo em `demo.py:128`. Conferi e são fictícios.
- RISCO Prazo: faltam 15h26 para 30/11 23h59.

## Maior retorno

1. **Recarregar o crédito de voz hoje e provar uma sessão em `617bcd6`.**
   - Ponham saldo na chave OpenAI (a reserva) ou no LiveKit Inference, com alarme de gasto e um teto que cubra até 12/12. Isso não precisa de commit, então vale também no congelamento.
   - Depois que o `/health` mostrar `617bcd6`, façam um tour com uma ligação e registrem no arquivo de evidência o `sha`, o modelo, a doca e a previsão, e a despedida.
   - **H1 7→8 = +1**, com caminho para 9 se a sessão passar limpa pelo HMAC.
2. **Um commit só de README até a tarde de 30/11.**
   - Coloquem o link do vídeo na linha 44 e o de `evidence/demo-ao-vivo-2026-11-29.md` na linha 38.
   - Citem a OpenAI GPT-Live em "Serviços externos" e ajustem as linhas 28 e 62. Ponham `/demo/*` e o trunk SIP em "Simulado / pré-existente" e atualizem a contagem de testes.
   - **S5 RISCO→OK.** É o único item que pode custar a submissão, e também protege H2 9 contra a contradição interna.
3. **Se for mexer em código de novo, só a correção do filtro, com teste.**
   - Ponham o filtro num `Handler` (ou nos loggers `livekit.plugins.openai`/`livekit.agents.*` que emitem o erro), guardem a referência da task e acrescentem um teste que logue por um logger filho.
   - Depois disso, congelem o código de voz.
   - **Protege H2 9** e garante que a tela diga "sem crédito" em vez de "erro". Se não houver tempo para provar ao vivo, não mexam: a reserva por texto já cobre parte dos casos.

## Observações

- O aviso `rodar.voz_indisponivel` só ajuda o júri se o `rodar-web` mostrar uma mensagem clara quando o atributo aparecer. Isso é do `rodar-web` e não foi conferido aqui.
- Para a demo e a final, mostrar "sem crédito" é melhor que o silêncio, mas é pior que a voz funcionando. O dinheiro da recarga é o investimento de maior retorno no H1 que resta.
- Deixem escrito no `infra/README.md` como desligar o tour e o `/demo/ligar` só pela configuração. Se o gasto disparar entre 01/12 e 12/12, não poderá haver commit (X8).
- A cena das ligações 53 e 54 ("Doca 1 daqui 20 minutos tá livre") continua sendo a melhor prova para o vídeo. Gravem o vídeo com essa cena **antes** de depender da demo ao vivo.
