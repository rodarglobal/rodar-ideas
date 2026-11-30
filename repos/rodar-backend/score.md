# Judge: rodar-backend, 2026-11-29 22:30

Gatilho: push na main de rodar-backend ba5c80f por HenryFacens. Commit avaliado: ba5c80f.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam 1d1h para 30/11 23h59 · Variação: **0** (era 16/20 em `eb2109e`)

Desde a rodada anterior (`eb2109e`) entraram 2 commits: `88c1760` feat(voz) e o merge `ba5c80f`. São 7 arquivos, +219/-2 linhas.
- **A ligação ao recebedor cai na despedida.** `_DesligaNaDespedida` em `voice_agent.py` só existe quando `role == "recebedor"`.
  - Se o agente se despede, ele espera a fala terminar de tocar (`wait_for_playout`), espera mais 1,5 s pelo atraso do SIP e chama `POST /v1/voice/encerrar`.
  - Se o recebedor se despede e o agente não responde em 8 s, a ligação também cai. Se o agente continua a conversa, não cai.
  - Se o backend falhar, o agente apaga a sala (`ctx.delete_room()`).
- **`eh_despedida`** é uma regex ancorada no fim da fala. Depois do "até mais" ou "tchau" só aceita palavras de cortesia. "Recebo até mais ou menos às 3" e "Tchau, mas antes me diz qual é a doca?" não encerram.
- **Backend:** o fechamento que estava no fim de `_vigiar` virou `_fechar()`, usado também pelo novo `ligacoes.encerrar_por_despedida`, que recusa sessão que não seja de recebedor (400). `sessoes.encerrar` ficou idempotente. O prompt do recebedor ganhou o passo 5: "só se despeça depois de registrar a resposta".
- **Testes:** 6 casos novos. São 13 frases de despedida (8 positivas, 5 negativas), os 4 caminhos do `_DesligaNaDespedida` (agente se despede, recebedor se despede sem resposta, agente segue a conversa, backend fora do ar) e 2 do endpoint (fecha com doca 4 e tira o SIP da sala; motorista recebe 400).

**Por que a nota não muda:** o commit melhora o fim da cena principal da demo. A ligação deixava de cair e ficava aberta até o teto de tempo. Agora ela termina como uma ligação de verdade, e isso aparece no vídeo. O desenho é bom: a regex tem casos negativos, há uma saída segura se o backend falhar e a sessão encerra de forma idempotente. Por outro lado, **nenhum dos três alertas da rodada anterior foi tratado**. O mais grave ficou mais provável: com a ligação caindo sozinha num "tchau", o fallback por transcrição registra como `respondida` qualquer fala do recebedor, até "Alô, quem fala? Tchau". O commit também abre um endpoint novo sem autenticação. O saldo fica em H1 8 e H2 8.

**Conferido nesta rodada:**
- Li o diff inteiro de `eb2109e..ba5c80f`, além de `_vigiar`, `_fechar`, `registrar_resposta` e `encerrar_por_despedida` em `ligacoes.py`, `_sessao_voice` em `api/llm.py`, `sessao_da_requisicao` em `conversa.py` e as dependências de auth em `api/deps.py`.
- Às 22h30 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` todos `true`, com **`sha: "eb2109e"`**. `eb2109e` entrou no ar e `ba5c80f` ainda não. `recebedor_modo` continua `"rtc"`.
- `requirements.txt`, `evidence/` (último commit em 28/11) e o link do vídeo no README não mudaram.
- Não rodei a suíte (esta CI não tem pytest). Não chamei `/v1/voice/encerrar` na produção, porque isso derrubaria uma ligação real, e não abri tour nem ligação, porque gastam crédito.

## Alertas

- **H1, piorou: o falso positivo de "respondida" ficou mais provável.**
  - `_fechar` continua registrando a resposta pela transcrição sempre que `dito` não está vazio. Não confere se `extrair_doca_previsao` achou doca, previsão ou `nao_recebe`.
  - Agora há dois caminhos novos que chegam ali. Um é o recebedor dizer "Alô? Quem fala? Tchau" e desligar em 8 s. O outro é o modelo se despedir antes de chamar a ferramenta, o que o GPT-Live já fez, segundo o STATUS (21h31).
  - Nos dois casos a ligação fica `respondida`, sem doca e sem previsão. O motorista ouve "Falei com o recebimento. Disseram que alô, quem fala, tchau", com `INTERRUPT`, e o evento `ligacao_nao_atendida`, que é a prova da tentativa, não sai.
  - O teste novo do endpoint cobre só o caminho feliz ("A doca 4 libera em 40 minutos, até mais").
  - Correção: em `_fechar`, só registre a resposta se doca, previsão ou `nao_recebe` vierem preenchidos. Senão, siga para `nao_atendida` e guarde o que foi dito. Junte 1 teste com "alô, tchau".
- **H2, novo: `/v1/voice/encerrar` não pede autenticação.**
  - As rotas `/v1/voice/*` não usam `exigir_login`. A sessão é escolhida por `X-Avisai-Sessao`, um id inteiro e sequencial. **Sem o header**, `sessao_da_requisicao` pega a sessão ativa mais recente.
  - Isso já valia para `/v1/voice/turn` e `/tool`, que aceitam injetar falas. O endpoint novo acrescenta isto: um `POST` anônimo derruba a ligação ao recebedor em andamento e a registra pela transcrição.
  - O risco de abuso durante a avaliação é baixo, mas o júri de H2 que ler `llm.py` vê isso. Correção barata: exija um segredo compartilhado entre agente e backend (o worker já monta `headers`) ou um token por sessão.
- **H1 e H2, sem mudança: `INTERRUPT` continua sem interromper uma fala proativa em andamento.** `await fala` continua dentro de `async with speech_lock` (`voice_agent.py:281`). A resposta do recebedor ao motorista (`ligacoes.py`, `prioridade="INTERRUPT"`) espera a fala anterior terminar. Continua sem teste.
- **H2, sem mudança: dependência do SDK sem versão fixa.** `livekit-agents>=1.8.8` e `livekit-plugins-openai>=1.8.8` continuam sem teto. O commit novo depende de mais uma API do SDK, `session.current_speech.wait_for_playout()`. Se ela falhar, cai num `except: pass` e a ligação pode ser cortada no meio da despedida.
- **H1, novo e menor: a regex pode cortar a ligação cedo.**
  - Uma fala do agente que termina em despedida encerra a ligação, mesmo que a resposta ainda não tenha sido registrada. Só o prompt (passo 5) impede isso.
  - O caso "recebedor se despede e o agente responde 'de nada'" depende do 8 s. Se a resposta do agente demorar mais que isso por latência, a ligação cai antes.
  - Nada disso tem medição com ligação real em `evidence/`.
- **RISCO (H1 na avaliação e custo), sem mudança:** `_ip()` continua confiando em `X-Forwarded-For[0]`. `/demo/tour` e `/demo/sessao` continuam sem teto global, e o limitador fica em memória. A reserva gasta a `LLM_API_KEY`. Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO (X6 e abuso), sem mudança:** `/demo/ligar` disca para números digitados por quem tem um token de `/auth/sso`, que não pede senha. O `FALA_RECEBEDOR` da demo é legível sem login, e a voz do visitante vai à OpenAI pela reserva sem essa ida estar declarada.
- **Declaração incompleta, sem mudança:** as linhas 78 e 475 do README ainda contradizem a reserva. As linhas 76 e 512 ("Serviços externos") não citam a OpenAI Realtime/GPT-Live, e o trunk SIP e `/demo/*` continuam fora de "Simulado / pré-existente".
- **RISCO (S5), sem mudança:** o README continua sem o link do vídeo de até 3 min. O lugar dele ainda é o comentário HTML da linha 44, e falta pouco mais de 1 dia.
- **H1:** `evidence/` não recebe nada desde 28/11 (`8b303db`). As correções de `eb2109e` e a despedida não têm nenhuma ligação real registrada com `sha`.
- **Herdados:** `chamados.monitorar` continua em paralelo com `loop_escalonamento`, `twilio_atendida` continua ambíguo, a 5e continua em 3/4 e `test_demo.py:8` continua com `(31) 99157-0000`.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e` e não cita `88c1760` (despedida). A linha "Testes e CI" não acompanha o total do README. Não há item marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A API está no ar com banco, LLM e LiveKit em `true` (`sha eb2109e`), e `ba5c80f` ainda está em deploy. A ligação que cai na despedida deixa a cena do recebedor crível no vídeo. O 9 continua fora de alcance: não há prova em `evidence/` com `sha` desde 28/11, o fallback transforma um "alô, tchau" em resposta (e agora é mais fácil chegar a ele), o `INTERRUPT` continua atrasando a resposta ao motorista e a causa do crédito esgotado continua aberta. |
| H2 | Implementação técnica | 8 | Mantém. Pontos fortes: uma regex ancorada com casos negativos de verdade, o fechamento extraído (`_fechar`) e reaproveitado em vez de duplicado, um encerramento idempotente, a saída segura `delete_room` testada com backend em 503 e os testes dos 4 caminhos com tempos injetados. Contra: um endpoint que muda estado sem autenticação e com fallback para "a sessão mais recente", o lock do `INTERRUPT` sem teste, o SDK sem versão fixa e o `except: pass` em volta do playout. Os defeitos de desenho da Demo continuam (IP confiado ao cliente, limitador em memória). |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 05h42 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork, criado em 22/11/2026 |
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`) e `demo.py:128`, que é mensagem de erro. O risco está no comportamento: `/demo/ligar` disca para números de terceiros, a fala do recebedor fica em leitura aberta e a voz do visitante vai à OpenAI sem declaração. Falta trocar `(31) 99157-0000` em `test_demo.py` |
| Segredo no git | — | OK | Nenhum `.env` nem padrão de credencial versionado |
| Mocks e terceiros | Declarados no README | OK, com ressalva | Falta a OpenAI Realtime/GPT-Live em "Serviços externos", as linhas 78 e 475 contradizem a reserva, e faltam o trunk SIP e `/demo/*` em "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200 com banco, `eb2109e`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 que vem do comportamento da Demo, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (22/11 05h42), X4, X3, X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones aparentemente fictícios em `.env.example`, `settings.py` e `seed.py`, e o exemplo em `demo.py:128`. Conferi e são fictícios.

## Maior retorno

1. **Link do vídeo na linha 44 do README e declarações corrigidas, hoje.**
   - Cite a OpenAI Realtime/GPT-Live em "Serviços externos" (linhas 76 e 512) e corrija as linhas 78 e 475.
   - Acrescente `/demo/*` e o trunk SIP em "Simulado / pré-existente".
   - **S5 RISCO→OK.** É o item mais barato e o único desta lista que pode custar a submissão.
2. **Um último commit só de correção até a tarde de 30/11, sem nada novo.**
   - Em `_fechar`, só marque `respondida` se a transcrição tiver doca, previsão ou "não recebe". Junte 1 teste com "alô, tchau".
   - Proteja `/v1/voice/*` com um segredo compartilhado entre o worker e o backend, e tire o fallback "sessão mais recente" quando faltar o header.
   - Fixe com `==` as versões de `livekit-agents` e `livekit-plugins-openai`.
   - Trate o `INTERRUPT` fora do `speech_lock` (1 teste).
   - **H2 8→9 = +1.** Também protege o H1 nos 12 dias de código congelado.
3. **Provar a Demo no ar com o `sha` final.**
   - Depois do deploy de `ba5c80f` ou do commit de correção, faça um tour completo na Vercel contra a AWS, com a ligação real pelo GPT-Live terminando na despedida.
   - Registre em `evidence/` o `sha`, o modelo que atendeu, a doca e a previsão registradas, o que o motorista ouviu e quantos segundos a ligação levou para cair depois do "até mais".
   - **H1 8→9 = +1.** A gravação também serve de cena para o vídeo.

## Observações

- Já são três commits seguidos no D-1 mexendo no caminho de voz (o lock de fala, o modelo de reserva e agora o encerramento). Cada um muda o que o júri vai ver sem uma ligação real registrada depois. Daqui até 30/11 23h59, só correções com teste, seguidas de um tour completo registrado em `evidence/`. Depois disso, nada.
- Confirmem que a chave OpenAI de produção tem saldo e acesso a `gpt-live-1`, e exponham no `/health` qual modelo de voz está ativo.
- Deixem documentado no `infra/README.md` como desligar o tour e o `/ligar` só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- Na próxima rodada, confiram se o `/health` mostra `ba5c80f` ou um commit posterior.
