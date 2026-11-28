# Judge: rodar-backend, 2026-11-28 17:25

Gatilho: push na main de rodar-backend bd28856 por HenryFacens. Commit avaliado: bd28856.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam 2d6h para 30/11 23h59 · Variação: **0** (era 16/20 em `a68df4e`)

Desde a rodada anterior (`a68df4e`) entrou 1 commit, `bd28856` feat(demo), com 8 arquivos e +245/-36 linhas:
- **`POST /demo/tour`.** Cria uma sala LiveKit só do visitante (`rodar-tour-<hex>`) e despacha o agente em modo guia, passando `{"modo": "tour", "idioma"}` na metadata do despacho. O agente pede o celular por voz, narra o roteiro que a tela manda pelo canal `rodar.control` e responde dúvidas curtas. Não tem rota, ferramentas nem registro da conversa. Os limites são `DEMO_TOURS_POR_IP=10` por hora e `DEMO_TOUR_MAX_S=900`, depois do qual a sala é apagada.
- **Refatoração do agente.** O tratamento do canal `rodar.control` sai do corpo de `voice_agent` e vira `_comando_fala` (validação pura, com teto de 600 caracteres no tour) e `_ouvir_falas`, que o fluxo do motorista e o tour passam a usar. A validação ficou mais estrita: o comando precisa ser um `dict` e `text` precisa ser `str` não vazio.
- **Prompt do tour** em PT e EN (`prompts.tour_demo`), com uma lista fechada de fatos ("não invente outros números"): franquia de 5 h, Lei 11.442, Task e escalonamento.
- **6 testes novos:** 3 em `test_demo.py` (token, despacho, sala única, 503 sem agente, 429 por IP, 422 para idioma desconhecido) e 3 em `test_voice_agent.py` (comandos válidos e recusados, instrução por idioma, roteiro nos dois idiomas).

**Por que a nota não muda:** o commit é limpo e bem testado, e a refatoração do canal de controle melhora o código existente. Para o júri que não instala nada, um guia por voz que conduz a Demo é um bom ganho de H1. Só que **nenhum dos furos de abuso da rodada anterior foi corrigido**, e a endpoint nova usa o mesmo `_ip()` contornável e **não tem teto global**. E agora `a68df4e` está em produção: `/demo/ligar` deixou de ser 404 e passou a ser 401, ou seja, está aberta a quem tiver um token, e o `/auth/sso` dá token sem senha. O risco que antes era de código passou a ser de produção.

**Conferido nesta rodada:**
- Li o diff inteiro de `a68df4e..bd28856`, além de `api/demo.py` (`_ip`, `ligar_demo`, `tour_demo`) e de onde se grava `FALA_RECEBEDOR` (`conversa.py:125`, que não mudou).
- Às 17h25 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` todos `true`, com **`sha: "a68df4e"`**. Sem token, `POST /demo/ligar` devolve **401** (antes era 404) e `POST /demo/tour` devolve **404**, porque `bd28856` ainda não estava no ar no momento da leitura, provavelmente com o deploy da CI em andamento. O `/health` continua sem informar se o trunk SIP está configurado.
- `recebedor_modo` continua `"rtc"`. No fluxo do produto, fora da Demo, a ligação ao recebedor continua sem chegar a ninguém.
- Não rodei a suíte, porque esta CI não tem pytest. Não fiz ligação nem abri tour: os dois gastam minutos pagos, e o tour pede o celular de quem testa.

## Alertas

- **RISCO (X6 e abuso), sem mudança e agora em produção: `/demo/ligar` deixa qualquer pessoa fazer o agente ligar para o celular de um terceiro.**
  - A endpoint está no ar (401 sem token). Como o `/auth/sso` não pede senha, conseguir um token é trivial.
  - O `aceite` continua sendo um booleano mandado pelo cliente, e `_ip()` (`api/demo.py:56`) ainda usa o **primeiro** valor de `X-Forwarded-For`, que quem chama controla.
  - O que sobra de proteção é 1 ligação por número a cada 10 min e o teto global de 20 por dia.
- **RISCO (X6), sem mudança: a fala de quem atende a ligação da Demo fica legível sem login.** `conversa.py:125` grava `FALA_RECEBEDOR` na rota 2, e as leituras (`/eventos`, `/cco/estado`, `/cco/stream`) seguem abertas.
- **RISCO (H1 na avaliação e custo), novo: `/demo/tour` não tem teto global.**
  - O único limite é por IP (10 por hora), e o IP vem do mesmo `X-Forwarded-For[0]` contornável.
  - Cada tour abre uma sessão de modelo realtime de até 15 min. Um script consegue abrir dezenas ao mesmo tempo, o que gasta crédito e pode esgotar a cota de sessões simultâneas de agente no LiveKit Cloud. Nesse caso, o tour **e** o `/demo/sessao` do jurado deixam de ter agente.
  - O limitador continua em memória e zera a cada deploy ou restart.
- **Ressalva menor do tour:** o token do visitante tem `canPublishData`, então quem tiver o token manda qualquer texto de até 600 caracteres pelo `rodar.control`, e o agente fala esse texto "exatamente", com a voz do RODAR. O efeito fica na sala do próprio visitante, mas isso permite gravar o agente dizendo qualquer coisa. O teto de 600 caracteres é um começo. Para o tour, uma lista fechada de etapas (`{"etapa": 3}` em vez de texto livre) resolveria.
- **H1: as duas funcionalidades da Demo ainda não têm prova no ar.** Não há uma ligação real em `evidence/` com o `sha` nem confirmação de que o trunk está configurado, e o tour ainda devolvia 404 na leitura.
- **RISCO (S5), sem mudança: o README ainda não tem o link do vídeo de até 3 min** (comentário HTML na linha 44).
- **Declaração incompleta, sem mudança.**
  - A tabela "Serviços externos" (linha 62) diz que a voz usa "Gemini Live", enquanto o tour usa `inference.RealtimeModel(model=settings.livekit_model)`. Confira se o README descreve o modelo que roda de fato.
  - Não diz que o Twilio Elastic SIP Trunk é por onde saem as ligações do agente e da Demo.
  - A seção "Simulado / pré-existente" não menciona `/demo/ligar` nem `/demo/tour`. O tour manda o celular falado pelo visitante ao provedor do modelo de voz, e isso merece uma linha.
- **Herdados, sem mudança:**
  - No fluxo do produto (`recebedor_modo="rtc"`), a ligação ao recebedor continua terminando `nao_atendida`.
  - `chamados.monitorar` continua em paralelo com `loop_escalonamento`.
  - O status `twilio_atendida` continua ambíguo.
  - `acompanhar_twilio` continua sem fallback para `ringing` até o fim do tempo.
  - As duas lacunas da fila (negação em `_FILA_NA_DOCA` e o ramo `complemento`) seguem abertas.
  - A 5e continua em 3/4.
  - `AVISO_RECEBEDOR` continua sendo registrado antes de alguém atender.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` cita `73f69bd`, `66e13fb` e o e2e, mas não menciona `a68df4e` nem `bd28856`, ou seja, nem a Demo com ligação nem o tour. Não há nada marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A API está no ar com banco, LLM e LiveKit, e `a68df4e` está confirmado no `/health`. O e2e no celular deu 20/20. O tour guiado por voz é exatamente o que um júri que não instala nada precisa. Mas, na leitura, o tour devolvia 404, a ligação da Demo não tem nenhuma prova de que completa contra a AWS, e as duas endpoints ficam expostas a esgotamento por qualquer visitante (teto diário global no `/ligar`, nenhum teto global no `/tour`). No fluxo do produto, o recebedor continua `nao_atendida`. |
| H2 | Implementação técnica | 8 | Mantém. Pontos fortes: a extração de `_comando_fala` e `_ouvir_falas` tira duplicação e endurece a validação; o despacho por metadata no JWT é um uso correto do LiveKit; cada tour tem sala única e teto de duração; e os 6 testes cobrem os caminhos de erro. Mas a endpoint nova repete os defeitos de desenho que a rodada anterior apontou: IP confiado ao cliente, limitador em memória e nenhum teto global num recurso que custa dinheiro. Também dá ao cliente um canal de texto livre que vira fala do agente. Os itens herdados seguem abertos (dois escalonamentos, `twilio_atendida`, nenhuma avaliação versionada do LLM). |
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
| X6 | Sem dado pessoal real | **RISCO** | Os literais do repo são fictícios: `+55119000000xx` e `+55199000000xx` no seed, e-mails `.test`. O risco está no comportamento da demo pública: `/demo/ligar`, agora em produção, disca para números digitados por qualquer pessoa, e a fala de quem atende fica em leitura aberta. O tour não grava nada, o que é bom, mas manda o celular falado pelo visitante ao provedor do modelo, e isso não está declarado. `test_demo.py` ainda usa `(31) 99157-0000`: troque pelo padrão `9000000xx` |
| Segredo no git | — | OK | Nenhum `.env`, `tfstate` ou `tfvars` real versionado |
| Mocks e terceiros | Declarados no README | OK, com ressalva | Faltam o SIP trunk do Twilio, `/demo/ligar` e `/demo/tour` na seção "Simulado / pré-existente", e o modelo de voz descrito na linha 62 precisa bater com o que roda |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200 com banco, `a68df4e`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 de `/demo/ligar`, que vem do comportamento do código, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (primeiro commit em 22/11/2026), X4 (público, não é fork), X3 (LICENSE), X7/X8 (main em dia), o README com execução, dependências, demo HTTPS, simulado e terceiros, e a ausência de `.env` e credenciais.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `settings.py:36` e `seed.py:36` (Carlos Andrade, `carlos@rotasul.test`). Conferi e são fictícios.

## Maior retorno

1. **Blindar as três endpoints da Demo num commit só, com testes, até 29/11.**
   - `_ip()`: use `CloudFront-Viewer-Address` ou o **último** valor de `X-Forwarded-For`. Isso corrige `/ligar`, `/sessao` e `/tour` de uma vez.
   - Dê ao `/demo/tour` um teto global de sessões simultâneas, por exemplo 5, e por hora. Troque o teto diário global do `/ligar` por um teto por hora.
   - Na rota de demonstração, não grave `FALA_RECEBEDOR`, ou grave só doca e previsão.
   - No tour, troque o texto livre do `rodar.control` por um índice de etapa.
   - **X6 RISCO→OK** e **H2 8→9 = +1**. Também impede que um curioso derrube a Demo do júri, o que protege o H1.
2. **Provar a Demo no ar.**
   - Depois do deploy de `bd28856`, faça um tour inteiro na Vercel contra a AWS que termine com a ligação real no celular de alguém do time, com o agente perguntando doca e previsão e o painel mostrando a resposta.
   - Registre isso em `evidence/` com o `sha` e exponha `sip_configurado` no `/health`.
   - **H1 8→9 = +1.** Isso também vira a cena central do vídeo, o que sobe H3 e H4 do projeto.
3. **Link do vídeo de 3 min na linha 44 do README.**
   - **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.

## Observações

- Pela terceira rodada seguida, o backend ganha funcionalidade de Demo em vez de fechar os furos apontados. Faltando 2 dias, **pare de adicionar endpoints públicas**. Mais uma superfície aberta não sobe nota, e um incidente durante os 12 dias de avaliação derruba.
- Se o item 1 não couber até 29/11 à noite, a saída segura é desligar `/demo/ligar` pela configuração (sem trunk, ela devolve 503) e deixar a ligação só no vídeo. O tour sem a ligação no fim continua valendo.
- Custo do tour: com o IP contornável e sem teto global, o gasto máximo de modelo realtime não tem limite. Ponha um alarme de gasto no LiveKit e na OpenAI ou Google antes de 30/11.
- Na próxima rodada, confira se o `/health` mostra `bd28856` ou um commit posterior e se `POST /demo/tour` deixou de devolver 404.
- A partir de 29/11, nada de pipeline nem Terraform. De 01/12 a 12/12 não pode haver commit (X8). Nesse período, a Demo só pode ser ligada ou desligada pela configuração do ambiente, sem mudar o código.
