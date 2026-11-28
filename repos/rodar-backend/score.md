# Judge: rodar-backend, 2026-11-28 12:23

Gatilho: push na main de rodar-backend 73f69bd por HenryFacens. Commit avaliado: 73f69bd.

**Nota do repo: 18 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 2 RISCOS · Prazo: faltam 2d11h para 30/11 23h59 · Variação: **0** (era 18/20 em `09e6a6b`)

Desde a rodada anterior (`09e6a6b`) entraram 3 commits:
- **`aaab76a` fix(livekit):** `LiveKitGateway.remove()` passa a usar `api.RoomParticipantIdentity`. Antes usava `api.RemoveParticipantRequest`, que não existe na livekit-api 1.x, e por isso o agente de uma sessão encerrada ficava na sala respondendo com a sessão vencida. Tem teste de regressão.
- **`c256045` fix(alertas):** `classificar()` tira a negação antes de classificar a fala, para que "sem avaria" e "nenhum problema" deixem de virar alerta crítico ao CCO. Tem 9 casos parametrizados.
- **`73f69bd` docs(readme):** o total de testes passa para 721 (435 no backend) e entra o link do e2e no celular (20 de 20 etapas).

Os dois defeitos foram **achados num e2e real no celular**. Esse é o tipo de prova que o H1 pede, e mostra que o time testa em hardware de verdade, não só com fakes.

**Conferido nesta rodada:**
- Li o diff inteiro de `09e6a6b..73f69bd`. Os dois fixes são pequenos, focados e vêm com teste.
- Não rodei a suíte, porque o ambiente da CI do júri não tem pytest. Os 435 testes vêm do `STATUS.md` do time.
- Rodei `classificar()` direto, sem pytest, para testar as bordas da regex de negação (ver *Alertas*).
- Às 12h23 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` devolveu `ok`, `banco_ok`, `llm_upstream` e `auth_obrigatoria` todos `true`, com **`sha: "09e6a6b"`**.
  - O push foi às 12h21, então o deploy de `73f69bd` provavelmente ainda estava rodando.
  - **Atenção:** por enquanto a correção do LiveKit não está no ar.
- O painel `https://rodar-web-beta.vercel.app/login` respondeu 200.
- `ocorrencias.py:137` (`_FILA_NA_DOCA`) e `tasks.py:283` estão iguais à rodada anterior: **as duas lacunas da fila continuam abertas**.
- A linha 44 do README continua sendo o placeholder do vídeo.

## Alertas

- **RISCO (S5), sem mudança: o README ainda não tem o link do vídeo de até 3 min** (linha 44, comentário HTML). É o único entregável deste repo ainda em aberto.
- **Novo: a regex de negação de `c256045` engole problema real.** Testei direto:
  - "não posso seguir porque quebrou" vira `aproximacao`/`info`.
  - "não anda mais porque quebrou" também vira `info`.
  - Motivo: `(?:\w+\s+){0,3}?` deixa até 3 palavras entre o "não" e a palavra-chave, e assim a negação alcança um verbo que não está negado.
  - Um falso negativo num alerta crítico é pior que o falso positivo que o commit corrigiu.
  - O estrago é limitado, porque o LLM ainda pode chamar `registrar_ocorrencia` pelo caminho das ferramentas. Ainda assim, o alerta direto ao CCO (`conversa.py:128`) se perde.
  - Os testes cobrem só "sem problema, mas o pneu furou", em que a vírgula separa as orações. Não cobrem uma causa ligada por conjunção.
- **Inconsistência: o mesmo commit trata negação nos alertas, mas não na fila.** `_FILA_NA_DOCA` ainda casa com "aqui não tem fila não", e o ramo `complemento` (`aberta is None`, `tasks.py:283`) ainda não passa por `deve_abrir_fila_separada`. A técnica nova está pronta para ser reaproveitada ali.
- **A 5e ainda falha 1 em 4 vezes**, porque o LLM não chama ferramenta na primeira fala. Está declarado no README.
- **O e2e no celular rodou contra o backend local, não contra a AWS.** O README diz isso só no link. Para o H1, a prova vale mais quando roda contra a demo pública.
- **Observado no STATUS e sem correção:** o terceiro nível do escalonamento faz uma ligação PSTN real pelo Twilio. Se isso acontecer na demo pública com um número fictício (X6), é uma chamada para um número que pode existir. Confirme que `twilio_configurado: true` em produção não disca para `+5519900000002`.
- O `STATUS.md` está em dia: cita `73f69bd`, os 435 testes e os dois fixes. Não há nada desatualizado.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 9 | Mantém. A demo pública responde com banco, LLM e auth. A validação contra a AWS dá 3/4 e 4/4 nos fluxos frágeis, e agora há um e2e de 20/20 etapas num celular real, com voz real, que achou e corrigiu dois defeitos visíveis ao usuário (agente fantasma na sala e alerta crítico falso a cada check-in). Não chega a 10 por três motivos: a 5e ainda falha 1 em 4, o e2e foi local, e a regex nova cria um falso negativo em alerta crítico. |
| H2 | Implementação técnica | 9 | Mantém. Os dois fixes são cirúrgicos, cada um com teste de regressão que explica o porquê. O teste do gateway confere o tipo real da livekit-api, o que é boa prática. As barreiras para o 10 continuam as mesmas: as lacunas da fila sem teste, a regex de negação com casos de borda sem cobertura e nenhuma avaliação versionada do LLM com taxa de acerto. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **18/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. O compromisso de manter a infra no ar está em `infra/README.md` |
| X6 | Sem dado pessoal real | OK | Os telefones seguem o padrão sequencial `9000000xx` e os e-mails usam `.test`. São fictícios. Os commits novos não acrescentam dado pessoal. Ver o alerta sobre a ligação Twilio real |
| Segredo no git | — | OK | Nenhum `.env`, `tfstate` ou `tfvars` real versionado |
| Mocks e terceiros | Declarados no README | OK | A seção "Simulado / pré-existente" continua completa |
| Link da demo | README | OK | API no CloudFront: 200 com banco. Painel na Vercel: 200 |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.**
- Deram OK:
  - X1, X3, X4 e X7/X8.
  - Em S4/S5: instruções, dependências, demo HTTPS e a declaração do que é simulado e de terceiros.
  - Em X6: não há `.env` nem credenciais.
- RISCO S5: o README não tem o link do vídeo.
- RISCO X6: telefones em `.env.example`, `settings.py`, `seed.py` e `test_auth.py`. Conferi e são fictícios.

## Maior retorno

1. **Link do vídeo de 3 min no README, na linha 44.**
   - Fecha o último RISCO de entregável do repo.
   - **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.
2. **Um commit pequeno em 29/11 que fecha a negação dos dois lados, com testes.**
   - Em `alertas._NEGACAO`, impedir que a negação atravesse conjunção ("porque", "que", "mas"), ou reduzir a janela para 0-1 palavra. Testar com "não posso seguir porque quebrou".
   - Reaproveitar a mesma negação em `_FILA_NA_DOCA`, para que "não tem fila" e "sem fila" não abram ocorrência.
   - Aplicar `deve_abrir_fila_separada` também no ramo `complemento` de `tasks.py:283`.
   - Depois, uma rodada de `validar_fluxos.py` contra o CloudFront.
   - Protege o H1 9 e, junto com o item 3, leva o **H2 de 9 para 10 = +1**.
3. **Avaliação do LLM e do classificador versionada, com a taxa de acerto em `evidence/`.**
   - Um conjunto de falas com o resultado esperado para cada uma, incluindo as negações acima e a 5e.
   - Rodar com o LLM real.
   - Para um júri de dados/ML, é a prova de que o modelo é medido. **H2 9→10 = +1**, junto com o item 2.
   - Bônus: repetir o e2e do celular contra a AWS pública, não contra o backend local, e citar o `sha`. **H1 9→10** fica possível se a 5e também estabilizar.

## Observações

- Achar bugs num e2e de hardware real e corrigi-los com teste no mesmo dia é exatamente o processo que um júri técnico quer ver. A nota só não sobe porque um dos fixes abriu uma borda nova.
- Na próxima rodada, confira se o `/health` mostra `73f69bd`. Essa é a primeira rodada em que o deploy leva código de verdade (o fix do LiveKit), e não só documentação.
- A partir de 29/11, nada de pipeline nem Terraform. O item 2 é a última mudança de código razoável. Se não couber em 29/11, deixe como está: o falso negativo é raro e o caminho do LLM cobre parte dele.
- Em 30/11, só três coisas: o link do vídeo, o `/health` com o último `sha` e uma rodada final de `validar_fluxos.py`.
- De 01/12 a 12/12 não pode haver commit (X8).
