# Judge: rodar-backend, 2026-11-30 09:28

Gatilho: push na main de rodar-backend 957486d por HenryFacens. Commit avaliado: 957486d.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 4 RISCOS · Prazo: faltam ~14h31 para 30/11 23h59 · Variação: **0** (era 16/20 em `617bcd6`)

Desde a rodada anterior (`617bcd6`) entraram 2 commits: `9f5a458` fix(voz) e o merge `957486d`. O diff mexe em 4 arquivos (+40/-13): `backend/app/infra/settings.py`, `backend/app/voice_agent.py`, `backend/tests/test_voice_agent.py` (2 testes novos) e `infra/envs/dev/variables.tf`.

- **O que entrou:**
  - O `voice-agent` sobe de 0,5 vCPU / 1 GB para 2 vCPU / 4 GB. O commit diz que a revisão 25 já está no ar e que o Terraform foi alinhado a ela.
  - O worker espera até 60 s (`VOZ_INIT_PROCESSO_S`) para o processo de conversa ficar pronto. Antes ele esperava 10 s, o padrão do LiveKit.
  - A consulta de cota do LiveKit Inference agora tem 2 s de timeout (`VOZ_CONSULTA_COTA_S`, antes 5 s) e corre em paralelo com `ctx.connect()`, numa `asyncio.Task` passada aos três modos.
- **O que o commit revela:** o diagnóstico mudou. Segundo a mensagem do commit, a voz ficava muda porque, com 0,5 vCPU, os processos eram mortos e recriados sem parar e a CPU ficava em 100%. Não era só falta de crédito. A mensagem também fala em "troca para o GPT-Live", o que indica que a reserva voltou a ser uma opção. Mas nada prova que a voz funciona hoje.

**Conferido nesta rodada:**
- Li o diff `617bcd6..957486d` inteiro, `voice_agent.py` entre as linhas 426 e 457 e o README nas linhas 6, 36, 38 e 40.
- Às 09h28 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "617bcd6"`**. O deploy de `957486d` ainda não tinha terminado.
- Não rodei a suíte: esta CI não tem pytest, Postgres nem `livekit`. Também não abri tour nem ligação, para não gastar crédito.

## Alertas

- **H1, principal: falta provar a voz ao vivo.** Esta rodada corrige uma causa real de voz muda (o worker sem CPU). Mesmo assim, desde `9e38349` nenhuma sessão de voz passou pelo código no ar: nem pelo gateway assinado, nem pelo aviso de `617bcd6`, nem pela máquina nova. A rodada anterior registrou que as duas fontes estavam sem crédito, e este commit não diz se houve recarga. Enquanto ninguém fizer **uma** sessão real em `957486d` e registrar a evidência, o júri pode abrir o tour e não ouvir nada. *Precisa de humano.*
- **Deploy pendente e possível perda da máquina nova:** o `/health` ainda mostra `617bcd6`.
  - O deploy da CI cria uma revisão nova da task definition a partir da atual. Confirmem que a revisão que ele criar mantém 2048/4096. Se ela for gerada a partir de uma revisão anterior à 25, a CPU volta a 0,5 vCPU e a voz volta a ficar muda.
  - Conferir no console da AWS ou com `aws ecs describe-task-definition`.
- **H2, defeitos herdados que continuam:**
  - O `_FalhaDoProvedor` continua instalado com `addFilter` no logger `livekit.agents` (linha 164). Esse filtro não vê registros que chegam de loggers filhos por propagação.
  - O `asyncio.create_task(avisar())` continua sem guardar a referência (linha 186).
- **H2, o que este commit acrescenta:**
  - A `Task` `modelo` nasce antes de `ctx.connect()`. Se `GET /voice/context` falhar (`raise_for_status`, linha 449), ela nunca é aguardada e gera um "Task exception was never retrieved".
  - O teste novo lê o atributo privado `server._initialize_process_timeout` e quebra se o LiveKit mudar esse detalhe interno.
  - Nada disso derruba a demo.
- **Contra o conselho anterior:** a rodada anterior pedia para congelar o código de voz. Este commit mexe de novo nos três modos de sessão no último dia. Desta vez a mudança tem justificativa (a voz não começava) e é pequena.
- **RISCO S5, sem mudança:** o README continua sem o link do vídeo de até 3 min. A linha 38 tem tours de 1 min do web e do mobile, mas não tem o vídeo da submissão.
- **Declaração incompleta, sem mudança:** a seção "Serviços externos" não cita a OpenAI GPT-Live como destino do áudio, e o README fala ora em Gemini Live, ora em OpenAI.
- **RISCO X6 e abuso, sem mudança:** `/demo/ligar` disca para números digitados por quem tem um token de `/auth/sso`, que não pede senha. A voz de quem atende vai para a OpenAI, e isso não está declarado.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e`/`ba5c80f`. Não cita o gateway assinado, o aviso de voz indisponível nem a máquina de 2 vCPU. O README fala em 483 testes no backend (linha 40), o STATUS em 490, e já existem pelo menos 6 testes novos depois disso. Nenhum item **Ok** do STATUS falta no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. A API HTTPS está no ar (`/health` 200, com banco, LLM e LiveKit), e `evidence/demo-ao-vivo-2026-11-29.md` prova duas ligações reais com doca e previsão gravadas. A máquina nova ataca uma causa concreta de voz muda e encurta a espera pela reserva, por isso a nota não cai. Também não sobe: a versão no ar ainda é `617bcd6`, não houve sessão de voz registrada e não se sabe se há crédito. Com uma sessão real em `957486d` registrada em `evidence/`, a nota vai a 8. |
| H2 | Implementação técnica | 9 | Mantém. A mudança é pequena, configurável (dois `Field` com limites) e documentada no código e no Terraform. A consulta de cota em paralelo com a entrada na sala é uma boa escolha, e há 2 testes novos, um deles para timeout na consulta de cota. Fica abaixo de 10 pelos defeitos herdados (filtro nos loggers filhos, task sem referência, IP do cliente, limitador em memória, dois escalonamentos em paralelo), pela task que pode ficar sem ser aguardada e pelo teste que depende de um atributo privado. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 05:42 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | RISCO (script), OK na rodada anterior | O script não conseguiu consultar a API do GitHub nesta rodada. O repo continua público e não é fork |
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`) e `+5511900000001` (`seed.py`). O risco está no comportamento de `/demo/ligar` com números de terceiros, e a voz vai à OpenAI sem declaração |
| X7/X8 | Prazo e congelamento | OK | main em dia. De 01/12 a 12/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada |
| Mocks e terceiros | Declarados no README | OK, com ressalva | A OpenAI GPT-Live não aparece em "Serviços externos". O trunk SIP e `/demo/*` não aparecem em "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200, ainda em `617bcd6`) |
| Link do vídeo | README | RISCO | Ausente. Os tours de 1 min não substituem o vídeo de até 3 min |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 4 RISCOS.**
- Deram OK: X1 (22/11), X3 (LICENSE), X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO X4: o script não checou o GitHub pela API (limite ou rede).
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example`, `settings.py` e `seed.py`. Conferi e são fictícios.
- RISCO Prazo: faltam 14h31 para 30/11 23h59.

## Maior retorno

1. **Fazer uma sessão real de voz em `957486d` e registrar a prova.**
   - Esperem o `/health` mostrar `957486d` e confirmem que o `voice-agent` está com 2048/4096 na revisão criada pela CI.
   - Garantam saldo na OpenAI ou no LiveKit Inference e ponham um alarme de gasto.
   - Façam um tour com uma ligação e registrem em `evidence/` o `sha`, o modelo usado, a doca, a previsão e a despedida.
   - **H1 7→8 = +1.**
2. **Um commit só de README até a tarde de 30/11.**
   - Ponham o link do vídeo de até 3 min e o de `evidence/demo-ao-vivo-2026-11-29.md`.
   - Citem a OpenAI GPT-Live em "Serviços externos" e unifiquem Gemini/OpenAI no texto. Ponham `/demo/*` e o trunk SIP em "Simulado / pré-existente" e atualizem a contagem de testes.
   - **S5 RISCO→OK.** É o único item que pode custar a submissão, e também protege o H2 9.
3. **Congelar o código de voz depois da prova do item 1.**
   - Só mexam de novo se a sessão real falhar.
   - Se sobrar tempo, uma correção pequena com teste: filtro num `Handler`, referência guardada para `avisar()` e `modelo.cancel()` no caminho de erro de `/voice/context`.
   - **Protege H2 9** e evita quebrar H1 a poucas horas do prazo, sem prova ao vivo.

## Observações

- A correção da CPU muda a leitura da rodada anterior: parte do silêncio pode ter sido o worker reiniciando sem parar, e não só falta de crédito. Vale registrar isso em `decisoes.md` com `/registrar`, porque explica ao time e ao júri por que a voz "sumia".
- A máquina com 2 vCPU / 4 GB ligada 24 h até 12/12 custa mais. Deixem escrito no `infra/README.md` como reduzir só pela configuração, sem commit, por causa do X8.
- O aviso `rodar.voz_indisponivel` só ajuda o júri se o `rodar-web` mostrar a mensagem. Isso não foi conferido aqui.
- A cena das ligações 53 e 54 ("Doca 1 daqui 20 minutos tá livre") continua sendo a melhor prova para o vídeo. Gravem o vídeo antes de depender da demo ao vivo.
