# Judge: rodar-backend, 2026-11-29 23:10

Gatilho: push na main de rodar-backend 9e38349 por HenryFacens. Commit avaliado: 9e38349.

**Nota do repo: 17 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~24h50 para 30/11 23h59 · Variação: **+1** (era 16/20 em `ba5c80f`)

Desde a rodada anterior (`ba5c80f`) entraram 2 commits: `14b26c6` fix(voz) e o merge `9e38349`. São 11 arquivos, +152/-40 linhas. É o commit "só de correção, sem nada novo" que a rodada anterior pediu no item 2 do *Maior retorno*, e ele trata os quatro pontos:
- **"Alô, tchau" não vira mais resposta.** Em `_fechar` (`ligacoes.py`), a transcrição só registra `respondida` se `extrair_doca_previsao` achar doca, previsão ou recusa. Senão, a ligação vai para `nao_atendida`, sai o evento `ligacao_nao_atendida` (a prova da tentativa) e o motorista e o CCO ouvem um texto próprio: "atendeu, mas não passou doca nem previsão". O teste é `test_alo_tchau_nao_vira_resposta_do_recebedor`.
- **Gateway de voz assinado.** `/v1/voice/context`, `/turn`, `/tool` e `/encerrar` exigem `x-avisai-voz`, um HMAC-SHA256 de `voz:<sessao_id>` com o `AUTH_SEGREDO`, comparado com `hmac.compare_digest`. Sem ele, a resposta é 401. `sessao_da_requisicao` deixou de cair na "sessão ativa mais recente" quando falta o id. Há um teste com 4 combinações inválidas (sem header, só a sessão, assinatura zerada, assinatura de outra sessão). Na AWS, api e voice-agent leem o mesmo segredo do Secrets Manager (`ecs.tf:40`, `common_secrets`).
- **`INTERRUPT` fora do `speech_lock`.** `session.interrupt(force=True)` roda antes do lock, e o teste novo prova que uma fala longa em curso é cortada sem esperar terminar.
- **SDK fixado:** `livekit-agents==1.9.0` e `livekit-plugins-openai==1.9.0`, em `requirements.txt` e em `requirements-dev.txt`.
- **De quebra:** `test_demo.py` trocou `(31) 99157-0000` por `(11) 90000-0000`. A tabela "O que falta para produção" do README agora diz a verdade: só `/v1/chat/completions` continua sem segredo próprio.

**Por que sobe 1:** H2 vai de 8 para 9, porque os quatro defeitos de desenho que o júri técnico acharia lendo `llm.py`, `ligacoes.py` e `voice_agent.py` foram corrigidos com teste, e de um jeito simples e justificado (HMAC por sessão sem infraestrutura nova, segredo já existente). H1 fica em 8: o comportamento que o júri vê melhorou no papel, mas **nada disso foi provado no ar**. Às 23h08 o `/health` ainda mostrava `sha: "ba5c80f"`, e `evidence/` não muda desde 28/11.

**Conferido nesta rodada:**
- Li o diff inteiro de `ba5c80f..9e38349`, `_segredo` em `infra/auth.py`, `chat_completions` em `api/llm.py`, os chamadores de `/v1/chat/completions` (`scripts/validar_fluxos.py`, `scripts/avaliar_conversas.py` e os testes, que mandam `?sessao=`, então o fim do fallback não os quebra) e o deploy em `ci.yml` (atualiza `api` e `voice-agent` e espera `services-stable` nos dois).
- Às 23h08 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com `sha: "ba5c80f"`. `9e38349` ainda está em deploy. `recebedor_modo` continua `"rtc"`.
- Não rodei a suíte (esta CI não tem pytest nem Postgres). Não abri tour nem ligação, porque gastam crédito e ligam para números reais.

## Alertas

- **H1, novo: o deploy de `9e38349` ainda não foi conferido, e agora é tudo ou nada para a voz.**
  - Com o gateway assinado, api e worker precisam do **mesmo** `AUTH_SEGREDO`. Na AWS eles leem o mesmo segredo, então deve funcionar. Mas, se o valor no Secrets Manager estiver vazio ou diferente entre as revisions, cada processo gera um segredo temporário (`_segredo_efemero`) e **toda** chamada do worker volta 401: o agente entra mudo, sem contexto e sem ferramentas. A api recusa subir com segredo curto só se `AUTH_OBRIGATORIA=true`, e o `/health` mostra `true`, o que reduz esse risco.
  - Durante o rolling deploy, um worker antigo (sem assinatura) que ainda atende uma sessão fala com a api nova e recebe 401. O efeito é passageiro, mas não façam o tour durante o deploy.
  - O mesmo vale localmente: com `AUTH_SEGREDO` vazio e `AUTH_OBRIGATORIA=false`, api e worker no Compose assinam com segredos diferentes e a voz para. O README manda preencher `AUTH_SEGREDO` (linha 115), mas não diz que sem ele a voz não funciona.
  - Correção: depois do deploy, confira se o `/health` mostra `9e38349` e faça **uma** sessão de voz com uma ferramenta chamada. Se quiser cobrir a falha silenciosa, o worker pode logar como erro o primeiro 401 do gateway.
- **H1, sem mudança: `evidence/` parada desde 28/11 (`09e6a6b`).** A despedida (`88c1760`), a reserva GPT-Live (`eb2109e`) e agora esta correção não têm nenhuma ligação real registrada com `sha`. É o que segura o H1 em 8.
- **RISCO (S5), sem mudança:** o README continua sem o link do vídeo de até 3 min. O lugar dele é o comentário HTML da linha 44.
- **Declaração incompleta, sem mudança:** a linha 79 ainda diz que "a conversa de voz em tempo real não passa por essa API, só pelo LiveKit Inference", e a linha 131 fala em "Gemini Live", mas com crédito esgotado a voz vai à OpenAI (GPT-Live) pela reserva (linhas 462 e 471). "Serviços externos" (linha 76) ainda não cita a OpenAI Realtime/GPT-Live. O trunk SIP e `/demo/*` continuam fora de "Simulado / pré-existente". A contagem de testes (483) ficou para trás com os 3 testes novos.
- **H2, menor: `nao_atendida` agora cobre também "atendeu e não respondeu".** O texto do evento separa os dois casos, mas o status é o mesmo. Para o CCO e para a prova de estadia isso basta; quem ler o modelo de dados pode estranhar. Um `atendida=True` já existe no evento, então não precisa mudar.
- **H2, menor: `/v1/chat/completions` continua sem assinatura.** Está declarado no README como item de produção, e é só o gateway de texto dos scripts. A assinatura de voz não tem validade nem nonce (é fixa por sessão), o que basta para uma rede interna e um id que expira com a sessão.
- **RISCO (H1 na avaliação e custo), sem mudança:** `_ip()` continua confiando em `X-Forwarded-For[0]`, `/demo/tour` e `/demo/sessao` continuam sem teto global e o limitador fica em memória. Alarme de gasto na OpenAI e no LiveKit: precisa de humano.
- **RISCO (X6 e abuso), sem mudança:** `/demo/ligar` disca para números digitados por quem tem um token de `/auth/sso`, que não pede senha. A voz do visitante vai à OpenAI pela reserva sem essa ida estar declarada.
- **Herdados:** `chamados.monitorar` em paralelo com `loop_escalonamento`, `twilio_atendida` ambíguo, a 5e em 3/4.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e` e não cita `88c1760` (despedida) nem `14b26c6` (esta correção). Não há item marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A API está no ar com banco, LLM e LiveKit em `true` (`sha ba5c80f`), e as correções tornam o fim da ligação ao recebedor honesto: "alô, tchau" vira tentativa registrada, não resposta falsa, e a resposta ao motorista corta a fala em curso. O 9 continua fora de alcance: `9e38349` não está no ar, não há prova em `evidence/` com `sha` desde 28/11, e o gateway assinado cria uma falha de tudo ou nada para a voz que ainda não foi conferida com uma sessão real. |
| H2 | Implementação técnica | 9 | Sobe 1. Os quatro defeitos que a rodada anterior apontou saíram com teste: HMAC por sessão com `compare_digest` e 4 casos negativos, o fim do fallback "sessão mais recente", a regra de "só é resposta se tiver doca, previsão ou recusa" com o caso "alô, tchau" e o `INTERRUPT` fora do lock com uma fala longa simulada. O SDK está fixado. O README registra o que ainda falta (`/v1/chat/completions`). Fica abaixo de 10 pelo IP confiado ao cliente, pelo limitador em memória, pelos dois mecanismos de escalonamento em paralelo e pela falha silenciosa quando o segredo diverge. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **17/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 05h42 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork, criado em 22/11/2026 |
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`), `demo.py:128` é mensagem de erro, e `test_demo.py` agora usa `(11) 90000-0000`. O risco está no comportamento: `/demo/ligar` disca para números de terceiros e a voz do visitante vai à OpenAI sem declaração |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada. `secrets_app.tf` só tem `CHANGE_ME` |
| Mocks e terceiros | Declarados no README | OK, com ressalva | Falta a OpenAI Realtime/GPT-Live em "Serviços externos", as linhas 79 e 131 contradizem a reserva, e faltam o trunk SIP e `/demo/*` em "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200 com banco, `ba5c80f`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 que vem do comportamento da Demo, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (22/11 05h42), X4, X3, X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones aparentemente fictícios em `.env.example:43`, `settings.py:40` e `seed.py:36` e `:105`, mais o exemplo em `demo.py:128`. Conferi e são fictícios.

## Maior retorno

1. **Link do vídeo na linha 44 do README e declarações corrigidas, até a tarde de 30/11.**
   - Cite a OpenAI Realtime/GPT-Live em "Serviços externos" (linha 76) e corrija as linhas 79 e 131.
   - Acrescente `/demo/*` e o trunk SIP em "Simulado / pré-existente". Diga, junto de `AUTH_SEGREDO`, que sem ele a voz para.
   - **S5 RISCO→OK.** É o item mais barato e o único desta lista que pode custar a submissão.
2. **Provar `9e38349` no ar e registrar em `evidence/`.**
   - Espere o `/health` mostrar `9e38349`. Faça um tour completo na Vercel contra a AWS, com uma ligação real ao recebedor que termine na despedida, e uma segunda em que o recebedor diga só "alô, tchau".
   - Registre o `sha`, o modelo que atendeu, a doca e a previsão registradas, o que o motorista ouviu e o tempo até a ligação cair.
   - **H1 8→9 = +1.** Também confirma que o gateway assinado não deixou a voz muda, e a gravação serve de cena para o vídeo.
3. **Parar de mexer no código de voz.**
   - Depois do item 2, só commit de documentação. Se o item 2 achar defeito, só a correção mínima com teste, e repita o item 2.
   - **Protege H1 8 e H2 9** nos 12 dias de código congelado (01/12 a 12/12, X8). Um quarto commit no caminho de voz sem prova em produção pode derrubar a cena principal da demo, e aí não há como corrigir.

## Observações

- São quatro commits seguidos no D-1 no caminho de voz. Este foi o certo: só correções, todas com teste, sem funcionalidade nova. Falta fechar o ciclo com uma ligação real registrada.
- Confirmem que a chave OpenAI de produção tem saldo e acesso a `gpt-live-1`, e exponham no `/health` qual modelo de voz está ativo.
- Deixem documentado no `infra/README.md` como desligar o tour e o `/ligar` só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
- Na próxima rodada, confiram se o `/health` mostra `9e38349` ou um commit posterior.
