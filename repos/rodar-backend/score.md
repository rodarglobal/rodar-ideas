# Judge: rodar-backend, 2026-11-29 21:40

Gatilho: push na main de rodar-backend eb2109e por HenryFacens. Commit avaliado: eb2109e.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam 1d2h para 30/11 23h59 · Variação: **0** (era 16/20 em `98774e6`)

Desde a rodada anterior (`98774e6`) entrou 1 commit, `eb2109e` feat(voz), com 10 arquivos e +171/-28 linhas:
- **Reserva de voz trocada para o GPT-Live** (`gpt-live-1`, `GPTLiveModel`). `gpt-realtime*` continua aceito pela API Realtime, escolhido por prefixo em `_modelo_voz()`.
- **Situação da operação por `append_thinking`** quando o modelo é o GPT-Live, que não aceita trocar instruções depois de a sessão começar. O texto é cortado em 1.800 caracteres (cerca de 500 tokens). Nos outros modelos o caminho é o de antes (`update_instructions`). A detecção é por `hasattr`.
- **A resposta do recebedor não se perde.** Em `_vigiar`, se o recebedor falou e a ligação acabou sem o modelo chamar `registrar_resposta_recebedor`, doca e previsão saem da transcrição pela regra da contingência e a ligação fica `respondida`, não `nao_atendida`. Isso vale para SIP e, por estar depois do laço, também para o timeout no RTC.
- **`normalizar_doca` e o novo `normalizar_motivo`** descartam "não informada pelo recebedor" e "nenhum motivo", para isso não ir à fala do motorista. A descrição da ferramenta pede para omitir os campos.
- **Testes:** são 9 casos novos (5 de doca e 7 de motivo parametrizados, 1 de transcrição no hangup SIP, 2 de reserva e 2 de `append_thinking`). O README passou a contar 483 testes no backend e 779 no projeto.

**Por que a nota não muda:** o commit fecha a metade de um defeito herdado. O recebedor que fala e desliga sem a ferramenta deixa de virar `nao_atendida`, e esse era o final da cena principal da demo. Tem teste e a mensagem do commit diz que foi verificado em ligações reais. Por outro lado, ele abre um falso positivo novo (ver Alertas), não fecha a regressão do `INTERRUPT` apontada na rodada anterior e aumenta a dependência de uma API nova do SDK, que continua sem versão fixa. O saldo fica em H1 8 e H2 8.

**Conferido nesta rodada:**
- Li o diff inteiro de `98774e6..eb2109e`, `_vigiar`, `registrar_resposta`, `_frase_motorista` e `transcricao_recebedor` em `ligacoes.py`, além de `_ouvir_falas` em `voice_agent.py`, que não mudou.
- Às 21h40 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` todos `true`, com **`sha: "98774e6"`**. `eb2109e` ainda não está no ar, provavelmente porque o deploy está em andamento. `recebedor_modo` continua `"rtc"`.
- `requirements.txt`, `api/demo.py` e a seção "Serviços externos" do README não mudaram.
- Não rodei a suíte (esta CI não tem pytest) e não abri tour nem ligação, porque os dois gastam crédito pago.

## Alertas

- **H1, novo: falso positivo de "respondida" no fallback por transcrição.**
  - Em `_vigiar`, qualquer fala do recebedor basta, mesmo um "Alô? Quem fala?" antes de desligar, para a ligação virar `respondida` com `atendida=True`, sem doca e sem previsão.
  - O motorista então ouve "Falei com o recebimento. Disseram que alô, quem fala." (`_frase_motorista` cai no `resumo`). O evento `ligacao_nao_atendida` não sai, e é ele que serve de prova da tentativa e leva ao escalonamento ao CCO.
  - O único teste cobre o caminho feliz ("Doca um que pode ser daqui a uma hora").
  - Correção: só registre pela transcrição se `extrair_doca_previsao` achar doca, previsão ou `nao_recebe`. Senão, siga para `nao_atendida` e guarde o que foi dito no resumo. Acrescente 1 teste com "alô".
- **H1 e H2, sem mudança: `INTERRUPT` continua sem interromper uma fala proativa em andamento.**
  - `await fala` continua dentro de `async with speech_lock` (`voice_agent.py`, em `_ouvir_falas`). Um `INTERRUPT` que chega durante outra fala espera ela terminar e, na prática, vira `APPEND`.
  - O próprio fallback novo publica a resposta do recebedor ao motorista com `prioridade="INTERRUPT"` (`ligacoes.py:257`). Ele também é atingido, assim como as respostas do CCO (`chamados.py`) e as mensagens (`mensagens.py`).
  - Continua sem teste.
- **H2, piorou: dependência do SDK sem versão fixa.**
  - `livekit-agents>=1.8.8` e `livekit-plugins-openai>=1.8.8` continuam sem teto. Agora o código também depende de `openai_plugin.realtime.GPTLiveModel` e de `append_thinking`, uma superfície de API nova e mais sujeita a mudar.
  - A detecção por `hasattr(realtime, "append_thinking")` falha em silêncio. Se o método mudar de nome, a situação da operação volta para `update_instructions`, que o GPT-Live recusa. O `except` do sync só registra no log e o agente segue sem contexto.
  - O corte em `[:1800]` tira o fim do estado, que pode ser a parte mais recente.
- **RISCO (H1 na avaliação e custo), sem mudança:** `_ip()` continua confiando em `X-Forwarded-For[0]`, e `/demo/tour` e `/demo/sessao` continuam sem teto global, com o limitador em memória. A reserva gasta a `LLM_API_KEY`, que também serve ao gateway de texto. Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO (X6 e abuso), sem mudança:**
  - `/demo/ligar` continua discando para números digitados por quem tem um token de `/auth/sso`, que não pede senha.
  - O `FALA_RECEBEDOR` da demo continua legível sem login.
  - A voz do visitante vai à OpenAI pela reserva sem essa ida estar declarada.
- **Declaração incompleta, só em parte corrigida:**
  - As linhas 447 e 470 agora citam o GPT-Live e a `LLM_API_KEY`.
  - A linha 475 continua dizendo que a voz "não depende dessa chave", e a 78 diz que "a voz usa o modelo LiveKit configurado". As duas contradizem a reserva.
  - Nem a linha 76 nem a 512 ("Serviços externos") citam a OpenAI Realtime/GPT-Live.
  - O trunk SIP e as rotas `/demo/*` continuam fora de "Simulado / pré-existente".
- **RISCO (S5), sem mudança:** o README continua sem o link do vídeo de até 3 min. Ainda é o comentário HTML da linha 44, e falta 1 dia.
- **H1:** a mensagem do commit diz "verificado em ligações reais", mas `evidence/` não recebeu nada desde 28/11 (`09e6a6b`, sobre `8b303db`). Sem registro com `sha`, essa verificação não conta para o júri.
- **Herdados:**
  - O recebedor `rtc` que **não** fala continua terminando `nao_atendida`, o que agora é correto. O que fala passou a ser registrado.
  - `chamados.monitorar` continua em paralelo com `loop_escalonamento`.
  - `twilio_atendida` continua ambíguo.
  - A 5e continua em 3/4.
  - `test_demo.py` continua com `(31) 99157-0000`.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `98774e6` e não cita `eb2109e` (GPT-Live e resposta pela transcrição). A linha "Testes e CI" ainda diz 425, e o README já diz 483. Não há item marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A API está no ar com banco, LLM e LiveKit em `true` (`sha 98774e6`), e `eb2109e` está em deploy. O commit melhora o final da cena da demo: o recebedor que fala deixa de virar "não atendida". O 9 continua fora de alcance porque o tour e a ligação não têm prova em `evidence/` com `sha`, o fallback novo transforma qualquer "alô" em resposta, o `INTERRUPT` continua atrasando a resposta ao motorista e a causa do esgotamento de crédito continua aberta. |
| H2 | Implementação técnica | 8 | Mantém. Pontos fortes: escolha de modelo por configuração com teste dos dois ramos, normalização com testes parametrizados (positivos e negativos, como "não tem doca livre" continuar como motivo) e reuso da regra determinística da contingência no fallback. Contra: a regressão do lock continua sem teste, a dependência de API nova do SDK é feita por `hasattr` e sem versão fixa, e o fallback não testa o caso negativo. Os defeitos de desenho da Demo continuam: IP confiado ao cliente, limitador em memória e nenhum teto global. |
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
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+55119000000xx` e `+55199000000xx` no seed, em `settings.py:40` e no `.env.example:43`, e-mails `.test`, e `demo.py:128` é uma mensagem de erro. O risco está no comportamento: `/demo/ligar` disca para números de terceiros, a fala do recebedor fica em leitura aberta e a voz do visitante vai à OpenAI sem declaração. Falta trocar `(31) 99157-0000` em `test_demo.py` |
| Segredo no git | — | OK | Nenhum `.env` nem padrão de credencial versionado |
| Mocks e terceiros | Declarados no README | OK, com ressalva | Falta a OpenAI Realtime/GPT-Live em "Serviços externos", as linhas 78 e 475 contradizem a reserva, e faltam o trunk SIP e `/demo/*` em "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200 com banco, `98774e6`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 que vem do comportamento da Demo, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (22/11), X4, X3, X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo.
- RISCO X6: telefones em `.env.example:43`, `settings.py:40`, `seed.py:36` e `seed.py:105`, e o exemplo em `demo.py:128`. Conferi e são fictícios.

## Maior retorno

1. **Um último commit só de correção, até a noite de 30/11, sem nada novo.**
   - No fallback de `_vigiar`, só marque `respondida` se a transcrição tiver doca, previsão ou "não recebe". Senão, siga para `nao_atendida` (1 teste com "alô").
   - Trate o `INTERRUPT` fora do `speech_lock` (1 teste).
   - Fixe com `==` as versões de `livekit-agents` e `livekit-plugins-openai`, que já sustentam o `GPTLiveModel`.
   - Em `_ip()`, use `CloudFront-Viewer-Address` e ponha um teto global no `/demo/tour` e no `/demo/sessao`.
   - **H2 8→9 = +1** e **X6 RISCO→OK**. Isso também protege o H1 nos 12 dias de código congelado.
2. **Provar a Demo no ar com o `sha` final.**
   - Depois do deploy de `eb2109e` ou do commit de correção, faça um tour completo na Vercel contra a AWS, com a ligação real pelo GPT-Live no fim.
   - Registre em `evidence/` o `sha`, o modelo que atendeu, a doca e a previsão registradas e o que o motorista ouviu.
   - **H1 8→9 = +1.** O "verificado em ligações reais" do commit vira prova, e a gravação serve de cena para o vídeo.
3. **Link do vídeo na linha 44 do README e declarações corrigidas.**
   - Cite a OpenAI Realtime/GPT-Live em "Serviços externos" (linhas 76 e 512) e corrija as linhas 78 e 475.
   - Acrescente `/demo/*` e o trunk SIP em "Simulado / pré-existente".
   - **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.

## Observações

- Dois commits seguidos no D-1 trocaram partes do caminho de voz (lock de fala, modelo de reserva). Cada troca de modelo no fim muda o comportamento que o júri vai ver. Daqui até 30/11 23h59, só correções com teste do caminho tocado **e** do vizinho, e depois um tour completo registrado.
- Exponham no `/health` qual modelo de voz está ativo (Gemini ou reserva). Confirmem que a chave OpenAI de produção tem saldo e acesso a `gpt-live-1`.
- Deixem documentado no `infra/README.md` como desligar o tour e o `/ligar` só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- Na próxima rodada, confira se o `/health` mostra `eb2109e` ou um commit posterior.
