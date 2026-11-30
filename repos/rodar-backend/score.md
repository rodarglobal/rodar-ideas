# Judge: rodar-backend, 2026-11-29 21:04

Gatilho: push na main de rodar-backend 98774e6 por HenryFacens. Commit avaliado: 98774e6.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam 1d2h para 30/11 23h59 · Variação: **0** (era 16/20 em `091fa5b`)

Desde a rodada anterior (`091fa5b`) entrou 1 commit, `98774e6` feat(voz), com 3 arquivos e +151/-11 linhas:
- **Confirmação de fim de fala.** O pedido de fala em `rodar.control` agora aceita um `id`, validado por `^[A-Za-z0-9_-]{1,64}$`. O agente espera o áudio terminar de tocar (`await fala`, e não só a geração). Depois disso, ou se a fala for interrompida ou falhar, ele responde só a quem pediu com `{event: "spoken", id, ok, interrupted}`, usando `destination_identities`. Também anuncia o atributo `rodar.fala_confirmada`, e a tela pode usá-lo para saber se dá para esperar a confirmação.
- **4 testes novos** em `test_voice_agent.py`, com dublês de sessão, sala e fala: fala confirmada a quem pediu, fala interrompida, falha com `ok=false` e fala sem `id` que não publica nada. O id inválido é ignorado e a fala continua valendo.
- README: o contrato do `/demo/tour` está documentado na tabela de endpoints, e os totais passaram para 467 testes no backend e 761 no projeto.

**Por que a nota não muda:** é um commit pequeno e bem feito, que tira uma adivinhação de UI (o indicador "falando" da sala) e põe um protocolo explícito no lugar, com degradação limpa. Melhora a sincronia do tour, que é a cena da demo. Mas ele cria uma **regressão de prioridade** (ver Alertas), e nenhum dos três pontos que impediam o 9 mudou. A causa do esgotamento de crédito continua aberta, o tour e a ligação continuam sem prova no ar e o recebedor do fluxo do produto continua terminando `nao_atendida`.

**Conferido nesta rodada:**
- Li o diff inteiro de `091fa5b..98774e6` e o bloco `_ouvir_falas` (linhas 181-219 de `voice_agent.py`). Procurei quem usa `INTERRUPT`: `chamados.py:213`, `mensagens.py:71` e `ligacoes.py:246`.
- Às 21h04 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` todos `true`, com **`sha: "091fa5b"`**. A reserva de voz da rodada anterior está no ar, e `98774e6` ainda não está, provavelmente porque o deploy está em andamento. `recebedor_modo` continua `"rtc"`.
- `api/demo.py`, `requirements.txt` e o README fora das duas linhas do diff ficaram iguais. Por isso os alertas de abuso, de versão e de declaração continuam como estavam.
- Não rodei a suíte (esta CI não tem pytest) e não abri tour nem ligação, porque os dois gastam crédito pago.

## Alertas

- **H1 e H2, regressão nova: `INTERRUPT` deixou de interromper uma fala proativa em andamento.**
  - Agora o `speech_lock` fica preso durante todo o playout (`await fala` dentro de `async with speech_lock`). Antes, `generate_reply` devolvia logo e o lock era liberado.
  - Um `INTERRUPT` que chega enquanto outra fala pedida por `rodar.control` está tocando fica esperando o lock, e só roda `session.interrupt(force=True)` depois que a fala anterior **terminou**. Na prática, vira um `APPEND`.
  - Isso atinge o produto, não só o tour: a resposta do CCO ao motorista (`chamados.py:213`), as mensagens (`mensagens.py:71`) e o retorno da ligação (`ligacoes.py:246`) usam `INTERRUPT`. Se cair em cima de um aviso longo, a resposta do CCO chega atrasada.
  - Nenhum dos 4 testes novos cobre um `INTERRUPT` durante uma fala em andamento.
  - Correção: trate o `INTERRUPT` **fora** do lock (chame `session.interrupt` antes de `async with`) ou solte o lock depois do `generate_reply` e espere a fala fora dele. Acrescente 1 teste.
- **RISCO (H1 na avaliação e custo), sem mudança: a causa do esgotamento de crédito continua aberta.**
  - `_ip()` continua lendo `X-Forwarded-For[0]`, que quem chama controla.
  - `/demo/tour` e `/demo/sessao` continuam sem teto global, e o limitador continua em memória.
  - Com a reserva já no ar (`091fa5b` em produção), o próximo abuso consome a `LLM_API_KEY`, que também serve ao gateway de texto.
  - Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO (X6 e abuso), sem mudança:**
  - `/demo/ligar` continua discando para números digitados por quem tiver um token de `/auth/sso`, que não pede senha.
  - O `FALA_RECEBEDOR` da rota de demonstração continua gravado e legível sem login.
  - A ida da voz do visitante à OpenAI, pela reserva, continua sem declaração.
- **Declaração incompleta, sem mudança:**
  - A linha 475 do README ainda diz que a voz "não depende dessa chave", o que contradiz a reserva, que já está em produção.
  - A OpenAI Realtime não aparece em "Serviços externos".
  - O trunk SIP e as endpoints `/demo/*` continuam fora de "Simulado / pré-existente".
- **H2, sem mudança:** `_inference_sem_credito` continua dependendo de um módulo privado do SDK, e `livekit-agents>=1.8.8` e `livekit-plugins-openai>=1.8.8` continuam sem teto de versão. O código novo também depende de `SpeechHandle` ser aguardável e expor `.interrupted`, o que reforça a necessidade de fixar a versão.
- **RISCO (S5), sem mudança:** o README ainda não tem o link do vídeo de até 3 min (comentário HTML na linha 44). Falta 1 dia.
- **H1:** em `evidence/` não há tour nem ligação real com `sha`. O último registro é de 28/11, sobre `8b303db`.
- **Herdados, sem mudança:**
  - O recebedor `rtc` continua terminando `nao_atendida`.
  - `chamados.monitorar` continua em paralelo com `loop_escalonamento`.
  - O status `twilio_atendida` continua ambíguo.
  - A 5e continua em 3/4.
  - `test_demo.py` continua com `(31) 99157-0000`.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` já cobre `091fa5b`, mas não cita `98774e6` nem a confirmação de fala. Não há nada marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A API está no ar com banco, LLM e LiveKit em `true`, e agora com a reserva de voz em produção (`sha 091fa5b`). O e2e no celular deu 20/20, e a confirmação de fala deixa o tour sincronizado com a tela. O 9 continua fora de alcance por quatro motivos: o tour e a ligação não têm prova no ar com `sha`, a causa do esgotamento segue aberta, o recebedor do fluxo do produto continua `nao_atendida`, e agora a resposta do CCO pode chegar atrasada atrás de um aviso. |
| H2 | Implementação técnica | 8 | Mantém. Pontos fortes: o protocolo de confirmação é bem desenhado, com id validado, resposta só a quem pediu, `ok=false` em falha para a tela não travar, anúncio por atributo para compatibilidade e 4 testes com dublês. Mas a regressão do lock em `INTERRUPT` passou sem teste. As dependências continuam sem versão fixa, o código continua dependendo de um módulo privado, e os defeitos de desenho da Demo continuam iguais: IP confiado ao cliente, limitador em memória e nenhum teto global. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+55119000000xx` e `+55199000000xx` no seed, em `settings.py:40` e no `.env.example:43`, e-mails `.test`, e o exemplo em `demo.py:128` é uma mensagem de erro. O risco está no comportamento: `/demo/ligar` disca para números de terceiros, a fala do recebedor fica em leitura aberta e a voz do visitante vai à OpenAI pela reserva sem declaração. Falta trocar `(31) 99157-0000` em `test_demo.py` |
| Segredo no git | — | OK | Nenhum `.env` nem padrão de credencial versionado |
| Mocks e terceiros | Declarados no README | OK, com ressalva | Falta a OpenAI Realtime em "Serviços externos", a linha 475 contradiz a reserva, e faltam o trunk SIP e `/demo/*` em "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200 com banco, `091fa5b`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 que vem do comportamento da Demo, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (22/11), X4, X3, X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo.
- RISCO X6: telefones em `.env.example:43`, `settings.py:40`, `seed.py:36` e `seed.py:105`, e o exemplo em `demo.py:128`. Conferi e são fictícios.

## Maior retorno

1. **Um último commit de correção, até a noite de 30/11, sem nada novo.**
   - Faça o `INTERRUPT` ser tratado fora do `speech_lock` e acrescente 1 teste de "INTERRUPT durante uma fala em andamento".
   - Em `_ip()`, use `CloudFront-Viewer-Address` ou o último valor de `X-Forwarded-For`.
   - Ponha um teto global de sessões simultâneas no `/demo/tour` e no `/demo/sessao`.
   - Fixe com `==` as versões de `livekit-agents` e `livekit-plugins-openai`.
   - **H2 8→9 = +1** e **X6 RISCO→OK**. Isso também protege o H1 nos 12 dias de código congelado.
2. **Provar a Demo no ar com o `sha` final.**
   - Depois do deploy de `98774e6` ou do commit de correção, faça um tour completo na Vercel contra a AWS, com a ligação real no fim.
   - Registre em `evidence/` o `sha`, o modelo que atendeu (o Gemini ou a reserva) e se as confirmações `spoken` chegaram.
   - **H1 8→9 = +1.** O mesmo registro serve de cena para o vídeo do projeto.
3. **Link do vídeo na linha 44 do README e declarações corrigidas.**
   - Cite a OpenAI Realtime em "Serviços externos" e corrija a linha 475.
   - Acrescente `/demo/*` e o trunk SIP em "Simulado / pré-existente".
   - **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.

## Observações

- A partir de agora, só correções que evitam incidente. Este commit é uma melhoria de UX do tour, o que é razoável no D-1, mas trouxe uma regressão. Cada commit novo até 30/11 precisa de um teste do caminho que ele toca **e** do caminho vizinho.
- Os commits recentes não registram o deploy da reserva, que já está no ar. Confirmem que a chave OpenAI de produção tem saldo e acesso a `gpt-realtime`, e exponham no `/health` qual modelo de voz está ativo.
- Deixem documentado no `infra/README.md` como desligar o tour e o `/ligar` só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- Na próxima rodada, confira se o `/health` mostra `98774e6` ou um commit posterior.
