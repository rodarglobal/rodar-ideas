# Judge: rodar-backend, 2026-11-29 20:39

Gatilho: push na main de rodar-backend 091fa5b por HenryFacens. Commit avaliado: 091fa5b.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam 1d3h para 30/11 23h59 · Variação: **0** (era 16/20 em `bd28856`)

Desde a rodada anterior (`bd28856`) entrou 1 commit, `091fa5b` feat(voz), com 7 arquivos e +117/-7 linhas:
- **Reserva do modelo de voz.** O LiveKit Inference começou a responder 429 (`inference_quota_exceeded`), e o agente entrava mudo em todas as salas. Agora, antes de cada sessão, `_modelo_voz()` faz um GET em `<gateway>/realtime`. Se a resposta for 429, a sessão usa `gpt-realtime` (voz `cedar`) direto na OpenAI com `LLM_API_KEY`. Com qualquer outra resposta ou com falha na consulta, continua no Gemini. A troca vale para os três modos: o motorista, o tour e o teste ao vivo.
- **4 testes novos** com `respx`: 429 vai para a reserva, 400 fica no Gemini, erro de rede fica no Gemini e, sem chave, nem consulta.
- README: a tabela de variáveis e a seção "Voz realtime" foram atualizadas, e os totais de testes passaram para 463 no backend e 755 no projeto.

**Por que a nota não muda:** o commit resolve bem um incidente real. A demo ficou muda em produção, e agora tem uma reserva testada que só entra quando há recusa explícita. Isso protege o H1. Mas o incidente é exatamente o esgotamento de crédito que a rodada anterior apontou como risco. A causa (nenhum teto global no `/demo/tour`, IP tirado de `X-Forwarded-For[0]`, que quem chama controla) **continua no código**. A reserva só muda de lugar a conta que se esgota, e agora é a mesma `LLM_API_KEY` do gateway de texto. Um abuso pode derrubar a voz **e** o `/v1/chat/completions` de uma vez.

**Conferido nesta rodada:**
- Li o diff inteiro de `bd28856..091fa5b`, além de `api/demo.py` (`_ip` na linha 56, que não mudou, e os limites por IP nas linhas 76, 109 e 140).
- Às 20h39 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` todos `true`, com **`sha: "bd28856"`**. Ou seja, `091fa5b` ainda não estava no ar, provavelmente com o deploy em andamento. `POST /demo/tour` sem token agora devolve **401** (antes era 404): a endpoint está em produção. `recebedor_modo` continua `"rtc"`.
- Não rodei a suíte (esta CI não tem pytest) e não abri tour nem ligação, porque os dois gastam crédito pago.

## Alertas

- **RISCO (H1 na avaliação e custo), agravado: o esgotamento de crédito já aconteceu, e a causa continua aberta.**
  - `/demo/tour` só tem limite por IP, e esse IP vem de `X-Forwarded-For[0]`, que se contorna. Não há teto global de sessões simultâneas nem por hora. O limitador fica em memória.
  - Com a reserva, o próximo esgotamento cai na `LLM_API_KEY`, a mesma chave do gateway de texto, dos scripts de avaliação e da transcrição offline. Se ela acabar durante os 12 dias de avaliação, o júri encontra a voz muda e também perde o texto.
  - Ponha um alarme de gasto na OpenAI e no LiveKit hoje.
- **RISCO (X6 e abuso), sem mudança: `/demo/ligar` continua discando para números digitados por quem tiver um token.**
  - O `/auth/sso` dá token sem senha, e o `aceite` é um booleano mandado pelo cliente.
  - O IP continua contornável. O que sobra de proteção é 1 ligação por número a cada 10 min e o teto global diário.
- **RISCO (X6), sem mudança:**
  - `FALA_RECEBEDOR` da rota de demonstração continua gravado (`conversa.py:125`) e legível sem login em `/eventos`, `/cco/estado` e `/cco/stream`.
  - Novo: com a reserva ativa, a voz do visitante, que fala o próprio celular no tour, passa a ir também para a **OpenAI**. Isso não está declarado.
- **Declaração incompleta e README contraditório:**
  - A linha 475 ainda diz que a voz "não depende dessa chave" (`LLM_API_KEY`), e as linhas 28, 62, 77 e 79 descrevem a voz como só Gemini ou só LiveKit Inference. A tabela "Serviços externos" (linha 62) não cita a OpenAI Realtime.
  - O trunk SIP do Twilio e as endpoints `/demo/ligar` e `/demo/tour` continuam fora da seção "Simulado / pré-existente".
- **H2, fragilidade nova:**
  - `_inference_sem_credito` importa `livekit.agents.inference._utils`, um módulo privado, e depende de o gateway responder 429 a um GET simples, um comportamento não documentado. Com `livekit-agents>=1.8.8` sem teto de versão, uma atualização pode quebrar isso em silêncio. O `except Exception` faz a sessão continuar no Gemini, e o agente volta a ficar mudo.
  - Cada sessão ganha uma consulta de até 5 s antes do agente falar.
  - Fixe a versão em `requirements.txt` (`==`).
- **RISCO (S5), sem mudança: o README ainda não tem o link do vídeo de até 3 min** (comentário HTML na linha 44).
- **H1: as funcionalidades da Demo continuam sem prova no ar.** Em `evidence/` não há tour nem ligação real com `sha`. O "verificado no Firefox Developer" do commit não diz contra qual ambiente foi feito.
- **Herdados, sem mudança:**
  - No fluxo do produto (`recebedor_modo="rtc"`), a ligação ao recebedor continua terminando `nao_atendida`.
  - `chamados.monitorar` continua em paralelo com `loop_escalonamento`.
  - O status `twilio_atendida` continua ambíguo.
  - A 5e continua em 3/4.
  - `test_demo.py` usa `(31) 99157-0000`, um número com cara de real.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` cobre `bd28856`, mas não cita o incidente de crédito nem `091fa5b`. Não há nada marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A API está no ar (banco, LLM e LiveKit em `true`, `bd28856` em produção, `/demo/tour` em 401 e não mais em 404), o e2e no celular deu 20/20, e a reserva devolve o áudio a uma demo que estava muda. O 9 continua fora de alcance: a voz ficou muda em produção no D-1, o tour e a ligação não têm prova no ar com `sha`, a causa do esgotamento segue aberta e o recebedor do fluxo do produto continua `nao_atendida`. |
| H2 | Implementação técnica | 8 | Mantém. Pontos fortes: a reserva só entra com recusa explícita e tem 4 testes de caminho que cobrem 429, outra resposta, erro de rede e falta de chave, e usar o plugin oficial `livekit-plugins-openai` é a escolha certa. Mas o commit depende de um módulo privado do SDK e de um comportamento não documentado do gateway, as dependências não têm versão fixa e a mesma chave serve para dois usos críticos. Os defeitos de desenho da Demo apontados nas duas últimas rodadas continuam iguais: IP confiado ao cliente, limitador em memória, nenhum teto global e texto livre no `rodar.control`. |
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
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+55119000000xx` e `+55199000000xx` no seed e no `.env.example`, e-mails `.test`, e o exemplo da linha 128 de `demo.py` é uma mensagem de erro. O risco está no comportamento: `/demo/ligar` disca para números de terceiros, a fala do recebedor fica em leitura aberta, e o celular falado no tour agora pode ir também para a OpenAI, sem declaração. Troque `(31) 99157-0000` em `test_demo.py` pelo padrão `9000000xx` |
| Segredo no git | — | OK | Nenhum `.env` nem padrão de credencial versionado. O teste usa `sk-teste` |
| Mocks e terceiros | Declarados no README | OK, com ressalva | A OpenAI Realtime não aparece na tabela "Serviços externos", e a linha 475 contradiz a reserva. Faltam também o trunk SIP e as endpoints `/demo/*` em "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200 com banco, `bd28856`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 que vem do comportamento da Demo, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (22/11), X4, X3, X7/X8 (main em dia) e o README com execução, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo.
- RISCO X6: telefones em `.env.example:43`, `settings.py:40`, `seed.py:36` e `seed.py:105`, e o exemplo em `demo.py:128`. Conferi e são fictícios.

## Maior retorno

1. **Um commit pequeno, até a noite de 29/11, que fecha a causa do esgotamento de crédito.**
   - `_ip()`: use `CloudFront-Viewer-Address` ou o **último** valor de `X-Forwarded-For`.
   - Ponha no `/demo/tour` e no `/demo/sessao` um teto global de sessões simultâneas, por exemplo 5.
   - Na rota de demonstração, não grave `FALA_RECEBEDOR`.
   - Ponha um alarme de gasto na OpenAI e no LiveKit (isso é configuração, não código).
   - **X6 RISCO→OK** e **H2 8→9 = +1**. Também é o que impede a demo de ficar muda de novo durante os 12 dias em que o código está congelado e só a configuração pode mudar, o que protege o H1.
2. **Provar a Demo no ar com `091fa5b`.**
   - Faça um tour completo na Vercel contra a AWS, de preferência com a ligação real no fim. Registre em `evidence/` o `sha`, o modelo que atendeu (o log do worker diz se foi o Gemini ou a reserva) e o print do painel.
   - **H1 8→9 = +1.** Isso também vira a cena do vídeo, o que sobe H3 e H4 do projeto.
3. **Link do vídeo de 3 min na linha 44 do README, junto com as declarações corrigidas.**
   - Cite a OpenAI Realtime na tabela "Serviços externos" (linha 62), corrija a linha 475 e acrescente `/demo/*` e o trunk SIP em "Simulado / pré-existente".
   - **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.

## Observações

- O incidente de 29/11 confirma o alerta das duas rodadas anteriores: a ameaça real à demo é o custo, não o código. A reserva ajuda, mas o código fica congelado de 01/12 a 12/12, e aí só se pode ligar e desligar a demo pela configuração. Deixem documentado no `infra/README.md` como, pela configuração, desligar o tour e o `/ligar`, trocar o modelo e esvaziar `LIVEKIT_RESERVA_MODELO`.
- Confirmem que a chave OpenAI de produção tem acesso a `gpt-realtime` e saldo. Sem isso, a reserva cai e o agente volta a ficar mudo, sem erro visível ao júri. Exponham no `/health` qual modelo de voz está ativo.
- A partir de agora, só correções que evitam incidente. Nenhuma endpoint nova. De 01/12 a 12/12 não pode haver commit (X8).
- Na próxima rodada, confira se o `/health` mostra `091fa5b` ou um commit posterior.
