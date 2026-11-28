# Judge: rodar-backend, 2026-11-28 13:10

Gatilho: push na main de rodar-backend 66e13fb por HenryFacens. Commit avaliado: 66e13fb.

**Nota do repo: 17 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 2 RISCOS · Prazo: faltam 2d10h para 30/11 23h59 · Variação: **-1** (era 18/20 em `73f69bd`)

Desde a rodada anterior (`73f69bd`) entraram 3 commits:
- **`f62f053` fix(alertas):** a negação agora só apaga a menção ao próprio problema ("sem/nenhum … problema", "não teve/tem/vou … problema/atrasar"). Verbo de defeito ("quebrou", "furou") nunca é apagado. Fecha o falso negativo apontado na rodada anterior e vem com 3 casos novos de regressão.
- **`8a91787` docs(readme):** o total de testes passa para 724 (438 no backend).
- **`66e13fb` fix(chamadas):** o 201 do Twilio deixa de contar como ligação feita. O backend consulta o status da chamada: `failed`, `busy`, `no-answer` e `canceled` caem no fallback RTC, e `in-progress`/`completed` viram `atendida`. Achado no celular real (o número do operador estava sem o 9). Tem 3 testes novos com um `FakeTwilio` que devolve uma sequência de status.

**Por que a nota cai, se os dois fixes são bons:** a rodada anterior não pesou um defeito que o próprio time registrou no `STATUS.md` (linhas 42, 97, 98 e 147). **A ligação ao recebedor nunca chega a ninguém em produção.** Isso pesa mais no H1 do que os dois fixes juntos, porque "avisa o recebedor antes da chegada" é a primeira frase do produto.

**Conferido nesta rodada:**
- Li o diff inteiro de `73f69bd..66e13fb`.
- Rodei `classificar()` direto, sem pytest, com 15 falas.
  - "Não posso seguir porque quebrou" e "não anda mais porque quebrou" agora dão `problema`/`critico`. O falso negativo foi corrigido.
  - "sem avaria", "nenhum problema", "não teve problema nenhum", "não vou atrasar" e "não houve atraso" dão `info`, como deveriam.
  - Sobram falsos positivos, que erram para o lado seguro: "não tenho problema" e "não tô com problema" ainda viram `critico`, porque "tenho" e "tô com" não estão na lista de verbos.
- Às 13h10 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` devolveu `ok`, `banco_ok`, `llm_upstream` e `auth_obrigatoria` todos `true`, com **`sha: "8a91787"`**.
  - O push de `66e13fb` foi às 13h09, então o deploy ainda estava rodando.
  - O fix do LiveKit (`aaab76a`), que a rodada anterior não viu no ar, agora está em produção.
  - O mesmo `/health` mostra **`recebedor_modo: "rtc"`** e **`ligar_recebedor_na_aproximacao: true`** (ver *Alertas*).
- O painel `https://rodar-web-beta.vercel.app/login` respondeu 200.
- `_FILA_NA_DOCA` e o ramo `complemento` de `tasks.py:283` estão iguais à rodada anterior. As duas lacunas da fila continuam abertas.
- A linha 44 do README continua sendo o placeholder do vídeo.
- Não rodei a suíte, porque esta CI não tem pytest.

## Alertas

- **RISCO (S5), sem mudança: o README ainda não tem o link do vídeo de até 3 min** (linha 44, comentário HTML).
- **H1: a ligação ao recebedor termina sempre em `nao_atendida` na demo pública.** O time diagnosticou e não corrigiu.
  - Em `recebedor_modo="rtc"`, que é o modo de produção, a "ligação" é uma sala LiveKit com um link (`pagina_recebedor`).
  - Esse link não é enviado a ninguém (não há SMS nem WhatsApp) e o painel não o mostra.
  - Para um jurado, isso aparece como "ligou para o recebedor e ninguém atendeu", em toda chegada.
  - O mecanismo funciona quando alguém entra na sala: a 4c passou 4/4 na validação. Falta a entrega do link, não a voz.
- **H2: há dois escalonamentos em paralelo para a mesma chegada.** `tasks.loop_escalonamento` (3 tentativas, liga para o recebedor no fim) e `chamados.monitorar` (5 lembretes, termina em `chamado_cco_timeout` sem ligar para ninguém) rodam juntos.
  - O segundo aparece por último na linha do tempo e dá a impressão de que o sistema desistiu.
  - Duas máquinas de estado para o mesmo evento é o tipo de acoplamento que um jurado técnico nota ao ler `on_chegada`.
- **Lacunas no fix do Twilio (`66e13fb`):**
  - Se a chamada continuar `ringing` depois de `twilio_acompanhar_s` (120 s), ou se `status()` devolver sempre `None` (erro na API do Twilio), o laço termina sem fallback. A chamada fica em `twilio_atendida` para sempre e ninguém é escalado. O Twilio costuma encerrar com `no-answer` antes disso, mas não há teste para esse caso.
  - O status `twilio_atendida` agora quer dizer "tocando". O nome engana quem lê o banco ou o painel.
  - `ligar()` espera até 8 s (`twilio_confirmacao_s`) antes de responder. Se for chamado como ferramenta do agente de voz, isso vira silêncio na conversa.
  - A solução é polling, não o `StatusCallback` do Twilio. É aceitável num hackathon, mas o webhook é o caminho idiomático.
- **X6 (cuidado operacional):** `twilio_configurado: true` em produção. O commit confirma que o terceiro nível disca para o celular real do operador. Os números do repo são fictícios, mas confirme que nenhum fluxo da demo pública disca para `+5519900000002` ou outro número de terceiro.
- **As lacunas da fila seguem abertas.** "Aqui não tem fila não" ainda casa `_FILA_NA_DOCA`, e o ramo `complemento` não passa por `deve_abrir_fila_separada`. A técnica de negação de `f62f053` já está pronta para ser reaproveitada ali.
- **A 5e ainda falha 1 em 4**, porque o LLM não chama ferramenta na primeira fala. Está declarado no README.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` cita `73f69bd` e não menciona `f62f053` nem `66e13fb`. O `decisoes.md` registra `f62f053`, mas não o fix do Twilio. Não há nada marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Cai de 9. A demo pública está no ar com banco, LLM e auth, o e2e no celular deu 20/20 e os dois fixes desta rodada tiram dois erros silenciosos: alerta crítico engolido e ligação que falha mas aparece como feita. Mas o primeiro verbo do produto, avisar o recebedor, não completa em produção: toda ligação ao recebedor termina `nao_atendida`, porque o link não chega a ninguém. Somam-se a 5e em 3/4 e um escalonamento paralelo que "desiste" na linha do tempo. Volta a 9 quando o link chegar ao recebedor (ou o painel o mostrar) numa rodada contra a AWS. |
| H2 | Implementação técnica | 9 | Mantém. Fixes focados, cada um com teste que explica o porquê, um fake de Twilio que simula a sequência de status e a decisão registrada em `decisoes.md`. A regex nova é mais estreita e testada nos dois sentidos. As barreiras para o 10 são os dois escalonamentos paralelos para o mesmo evento, o polling sem timeout final no Twilio, as lacunas da fila sem teste e nenhuma avaliação versionada do LLM com taxa de acerto. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **17/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. O compromisso de manter a infra no ar está em `infra/README.md` |
| X6 | Sem dado pessoal real | OK | Telefones no padrão `9000000xx`, e-mails `.test`, fake de teste com `+5531999990000`. São fictícios. Ver o alerta sobre a ligação Twilio real em produção |
| Segredo no git | — | OK | Nenhum `.env`, `tfstate` ou `tfvars` real versionado |
| Mocks e terceiros | Declarados no README | OK | A seção "Simulado / pré-existente" continua completa. A cascata Twilio está descrita na linha 493 |
| Link da demo | README | OK | API no CloudFront: 200 com banco. Painel na Vercel: 200 |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.**
- Deram OK: X1, X3, X4, X7/X8, as instruções de execução, as dependências, a demo HTTPS, a declaração do que é simulado e de terceiros, e a ausência de `.env` e credenciais.
- RISCO S5: o README não tem o link do vídeo.
- RISCO X6: telefones em `.env.example:42`, `settings.py:36`, `seed.py:36/105` e `test_auth.py:12`. Conferi e são fictícios.

## Maior retorno

1. **Entregar o link da sala ao recebedor, em 29/11.**
   - O mínimo é o painel mostrar `pagina_recebedor` na Task/ligação, como já existe o "Abrir operador" para o CCO. Isso é um campo na resposta de `/cco/estado` aqui e um botão em `rodar-web`.
   - Alternativa: enviar o link por SMS via Twilio, que já está configurado, para um número da equipe.
   - Desligue também `chamados.monitorar` na chegada, ou faça ele só registrar, para não haver uma segunda linha do tempo que "desiste".
   - Depois, uma rodada contra a AWS com o recebedor atendendo pelo link, e o `sha` citado em `evidence/`.
   - **H1 8→9 = +1.** Também protege o H3 do projeto, porque o vídeo pode dizer "ligamos pro recebedor" com prova.
2. **Link do vídeo de 3 min na linha 44 do README.**
   - Fecha o último RISCO de entregável do repo: **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.
3. **Um commit pequeno de robustez, com testes.**
   - No fim de `acompanhar_twilio`, se ninguém atendeu até `twilio_acompanhar_s`, chamar `_fallback` (timeout e `None` contínuo).
   - Reaproveitar a negação de `f62f053` em `_FILA_NA_DOCA` e aplicar `deve_abrir_fila_separada` no ramo `complemento`.
   - Somado a uma avaliação versionada do classificador e do LLM em `evidence/` (falas e resultado esperado, com taxa de acerto), é o que leva o **H2 de 9 para 10 = +1**. Para um júri de dados/ML, a taxa medida pesa.

## Observações

- O ciclo "e2e em hardware real, achar o bug, corrigir com teste no mesmo dia" se repetiu pela terceira vez. O fix do Twilio é exatamente o tipo de erro silencioso que derruba uma demo ao vivo. É processo de time maduro.
- A queda de 18 para 17 não vem de regressão no código. Vem de um defeito que o próprio time diagnosticou e documentou, e que a rodada anterior não pesou. Corrigir isso vale mais do que qualquer outro item de código que ainda cabe no prazo.
- Na próxima rodada, confira se o `/health` mostra `66e13fb`.
- A partir de 29/11, nada de pipeline nem Terraform. O item 1 é a última mudança de produto razoável. Se ele não couber, **não diga no vídeo** que o sistema liga para o recebedor sem mostrar alguém atendendo.
- Em 30/11, só três coisas: o link do vídeo, o `/health` com o último `sha` e uma rodada final de `validar_fluxos.py`.
- De 01/12 a 12/12 não pode haver commit (X8).
