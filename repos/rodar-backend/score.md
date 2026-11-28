# Judge: rodar-backend, 2026-11-28 13:55

Gatilho: push na main de rodar-backend a68df4e por HenryFacens. Commit avaliado: a68df4e.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam 2d10h para 30/11 23h59 · Variação: **-1** (era 17/20 em `66e13fb`)

Desde a rodada anterior (`66e13fb`) entrou 1 commit, `a68df4e` feat(voz), com 9 arquivos e +353/-10 linhas:
- **Operador por SIP com o agente falando.** Com `LIVEKIT_SIP_TRUNK_ID`, `chamadas_agente.ligar` disca o operador pelo trunk SIP para a sala onde o agente LiveKit conversa. A voz fixa do Twilio deixa de ser o primeiro nível. A cascata fica SIP com agente → Twilio PSTN → sala RTC no navegador. `acompanhar_sip` tem saída por tempo e cai no fallback quando ninguém atende. Isso fecha, para a perna SIP, a lacuna de "polling sem fim" apontada na rodada anterior.
- **`POST /demo/sessao` e `DELETE /demo/sessao/{id}`.** A primeira reinicia a rota de demonstração (`DEMO_ROTA_ID=2`) e abre uma sessão real de motorista, com as ferramentas do app. O DELETE só encerra sessões dessa rota.
- **`POST /demo/ligar`.** O agente liga por SIP para o celular que o visitante digita, e o visitante faz o papel do recebedor. Exige aceite e celular BR. Os limites são 1 ligação por número a cada 10 min, 3 por IP por hora e 20 por dia, e a chamada dura no máximo 180 s. No banco e nos eventos o número fica mascarado (`+55•••••0000`).
- São 10 testes novos: 7 em `test_demo.py` e 3 de SIP em `test_chamada_twilio.py`. O README passa a falar em 745 testes, 453 deles no backend.

**Por que a nota cai, se a ideia é boa:** colocar o júri no papel do recebedor, recebendo a ligação no próprio celular, é a melhor resposta possível ao alerta principal da rodada anterior ("a ligação ao recebedor nunca chega a ninguém"). Mas o commit abre ao público uma endpoint que **liga para qualquer celular brasileiro**, e as proteções dela são contornáveis. Ela também grava a fala de quem atende num lugar que qualquer pessoa lê. E ainda não está no ar. O código é bom, mas o desenho de abuso tem dois furos concretos. Um jurado técnico (Palantir, C6) acha os dois em cinco minutos.

**Conferido nesta rodada:**
- Li o diff inteiro de `66e13fb..a68df4e`, além de `api/demo.py`, `servicos/chamadas_agente.py`, `servicos/ligacoes.py:ligar`, `infra/auth.py:LimiteChamadas` e `api/deps.py:exigir_login`.
- Às 13h55 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream` e `auth_obrigatoria` todos `true`, com **`sha: "66e13fb"`**. O fix do Twilio da rodada anterior está em produção. `a68df4e` **ainda não está**: `POST /demo/ligar` devolve **404**. O `/health` não informa se o trunk SIP está configurado. Em `infra/envs/dev/secrets_app.tf:16`, `LIVEKIT_SIP_TRUNK_ID = ""` é o valor inicial, e o valor real está no Secrets Manager, que não vi.
- `recebedor_modo` continua `"rtc"` e `ligar_recebedor_na_aproximacao` continua `true`. No fluxo do produto, fora da Demo, a ligação ao recebedor continua sem chegar a ninguém.
- Não rodei a suíte, porque esta CI não tem pytest. Os testes novos usam `fake_livekit`, e nenhum disca de verdade.

## Alertas

- **RISCO (X6 e abuso): `/demo/ligar` deixa qualquer pessoa fazer o agente ligar para o celular de um terceiro.**
  - O `exigir_login` não é barreira, porque o `/auth/sso` não pede senha (está declarado no README). Basta um `curl` com qualquer e-mail para ter um token.
  - O `aceite` é um booleano que o próprio cliente manda. Ele não prova que o número é de quem digitou.
  - O limite por IP é contornável. `_ip()` (`api/demo.py:44`) usa o **primeiro** valor de `X-Forwarded-For`. O CloudFront acrescenta o IP real no fim desse cabeçalho, então o primeiro valor é o que o cliente quiser. O limite de "3 por IP por hora" não segura ninguém.
  - O que resta são 1 ligação por número a cada 10 min e o teto global de 20 por dia. Ou seja, até 20 ligações por dia de um robô da RODAR para desconhecidos, com o nome da transportadora e do motorista do seed.
- **RISCO (X6): a fala de quem atende fica legível sem login.**
  - O número é mascarado, mas a transcrição não. A ligação da Demo abre uma `SessaoAgente` de papel `recebedor`, e `conversa.py:125` grava cada frase como `FALA_RECEBEDOR` na rota 2.
  - Pelo README (linha 65), "as leituras (`GET`, SSE e WebSocket) seguem abertas". Quem atender e disser o próprio nome, o da empresa ou outra coisa fica com essa fala exposta em `/eventos`, `/cco/estado` e `/cco/stream` da rota de demonstração.
  - É dado pessoal real de terceiro na demo pública, exatamente o que o item 6.9 proíbe.
- **RISCO (H1 na avaliação): qualquer pessoa pode derrubar a Demo do júri.**
  - O teto de 20 ligações por dia é **global**. Um visitante (ou um script com `X-Forwarded-For` trocado) gasta as 20 em poucos minutos, e o jurado que tentar depois recebe 429 "limite diário atingido".
  - O mesmo vale para `/demo/sessao`. Com 10 por IP por hora, também contornável, cada chamada **reinicia a rota 2** (`rotas.reset`). Dois jurados ao mesmo tempo, ou um curioso, zeram a sessão um do outro no meio da conversa.
  - O `LimiteChamadas` fica em memória: zera a cada deploy ou restart do ECS e se multiplica pelo `desired_count`.
- **H1: a funcionalidade nova não está no ar** (404 às 13h55) e depende de um trunk SIP cuja configuração em produção não aparece em nenhum lugar verificável. Até haver uma ligação real registrada em `evidence/` com o `sha`, ela conta como promessa.
- **RISCO (S5), sem mudança: o README ainda não tem o link do vídeo de até 3 min** (linha 44, comentário HTML).
- **Herdados, sem mudança:**
  - No fluxo do produto (`recebedor_modo="rtc"`), a ligação ao recebedor continua terminando `nao_atendida`.
  - `chamados.monitorar` continua em paralelo com `loop_escalonamento`.
  - `acompanhar_twilio` continua sem fallback quando a chamada fica `ringing` até o fim do tempo.
  - As duas lacunas da fila (`_FILA_NA_DOCA` com negação e o ramo `complemento`) seguem abertas.
  - A 5e continua em 3/4.
  - O status `twilio_atendida` agora também quer dizer "ligação SIP tocando" (`chamadas_agente.py:443`), o que deixa o nome mais enganoso.
- **`AVISO_RECEBEDOR` registrado antes de alguém atender.** `ligacoes.ligar` registra "Recebedor avisado antes da chegada" logo depois de discar. Isso já acontecia antes, mas na Demo fica visível: o painel mostra "avisado" mesmo quando o visitante não atende.
- **Declaração de terceiros incompleta.** "Serviços externos" no README cita "LiveKit … SIP conforme plano" e "Twilio opcional para a primeira tentativa de ligação ao operador". Não diz que o Twilio agora é o **Elastic SIP Trunk** por onde saem as ligações do agente e a ligação da Demo. A seção "Simulado / pré-existente" também não menciona `/demo/ligar`, que só aparece na tabela de rotas.
- **STATUS desatualizado:** o `repos/rodar-backend/STATUS.md` cita `73f69bd` e não menciona `66e13fb` nem `a68df4e`. Não há nada marcado **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém. A demo pública está no ar com banco, LLM e auth, com `66e13fb` confirmado no `/health`. O e2e no celular deu 20/20. Se funcionar, a ligação da Demo ao celular do visitante resolve o maior buraco de H1 ("avisar o recebedor" nunca completa). Mas às 13h55 ela devolvia 404, o trunk em produção não é verificável e qualquer pessoa consegue esgotar o teto diário ou reiniciar a rota 2 na hora em que o júri estiver usando. No fluxo do produto, o recebedor continua `nao_atendida`. Sobe para 9 com uma ligação real registrada contra a AWS e os limites blindados. |
| H2 | Implementação técnica | 8 | Cai de 9. Há pontos fortes: a cascata SIP → PSTN → RTC com fallback por tempo, a máscara do número antes de gravar, o teto de duração por ligação, a restrição do DELETE à rota de demonstração e 10 testes que cobrem aceite, formato, janela por número, IP, falta de trunk e as três saídas do SIP. Mas uma endpoint que gasta dinheiro e liga para terceiros confia num cabeçalho que o cliente controla (`X-Forwarded-For[0]`), usa um limitador em memória e deixa a transcrição de quem atende em leitura aberta. São defeitos de desenho de segurança, não de detalhe. Os barreiras herdadas também seguem (dois escalonamentos, `twilio_atendida` ambíguo, nenhuma avaliação versionada do LLM). |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. O compromisso de manter a infra no ar está em `infra/README.md` |
| X6 | Sem dado pessoal real | **RISCO** | Os números do repo são fictícios: o seed usa `+55119000000xx` e `+55199000000xx`, a mensagem de erro em `demo.py:94` é o exemplo "(11) 91234-5678" e os e-mails são `.test`. Mas `/demo/ligar` disca para números reais digitados por qualquer pessoa, e a fala de quem atende fica legível sem login (ver *Alertas*). Também há um detalhe: `test_demo.py` usa `(31) 99157-0000`, que tem cara de número real. Nunca é discado (fake), mas troque pelo padrão `9000000xx` |
| Segredo no git | — | OK | Nenhum `.env`, `tfstate` ou `tfvars` real versionado. `secrets_app.tf` só tem valores vazios |
| Mocks e terceiros | Declarados no README | OK, com ressalva | A seção "Simulado / pré-existente" está completa para o que já existia. Falta dizer que o Twilio é o Elastic SIP Trunk das ligações do agente e da Demo, e listar `/demo/ligar` ali |
| Link da demo | README | OK | API no CloudFront: 200 com banco (`66e13fb`). A Demo nova ainda devolve 404 |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 de `/demo/ligar`, que achei lendo o código, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (primeiro commit em 22/11/2026), X4 (público, não é fork), X3 (LICENSE), X7/X8 (main em dia), as instruções de execução, as dependências, a demo HTTPS, a declaração do que é simulado e de terceiros, e a ausência de `.env` e credenciais.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `demo.py:94`, `settings.py:36` e `seed.py:36` (Carlos Andrade, `carlos@rotasul.test`). Conferi e são fictícios. O risco real de X6 está no comportamento de `/demo/ligar`, não nesses literais.

## Maior retorno

1. **Blindar `/demo/ligar` e `/demo/sessao` antes do deploy, em 28 ou 29/11, com testes.**
   - Tire o IP do cabeçalho `CloudFront-Viewer-Address` ou do **último** valor de `X-Forwarded-For`, nunca do primeiro.
   - Na ligação da Demo, não grave `FALA_RECEBEDOR`, ou grave só o resultado estruturado (doca e previsão). Outra saída é esconder a rota de demonstração das leituras abertas.
   - Troque o teto diário global por um teto por hora, para ninguém esgotar a Demo do júri de uma vez. Guarde os limites no Postgres em vez de memória.
   - No `/demo/sessao`, não reinicie a rota se já houver uma sessão ativa nela.
   - **X6 RISCO→OK** e **H2 8→9 = +1**. Também protege o H1 durante a avaliação.
2. **Colocar a ligação da Demo no ar e provar.**
   - Configure o trunk no Secrets Manager e exponha `sip_configurado` no `/health`.
   - Faça uma ligação real para o celular de alguém do time contra a AWS, com o agente perguntando doca e previsão e o painel mostrando a resposta. Registre isso em `evidence/` com o `sha`.
   - **H1 8→9 = +1.** Também dá ao vídeo o momento mais forte do produto: "o júri recebe a ligação do recebedor". Isso sobe o H3 do projeto.
3. **Link do vídeo de 3 min na linha 44 do README.**
   - **S5 RISCO→OK.** É o item mais barato e o único que pode custar a submissão.

## Observações

- A direção do commit é a certa. Trocar a voz fixa do Twilio pelo agente falando na ligação, e deixar o jurado ser o recebedor, transforma a frase do pitch numa experiência. O problema não é a ideia, é que ela foi publicada com a mesma confiança de uma ferramenta interna.
- Se o item 1 não couber até 29/11 à noite, a alternativa mais segura é desligar `/demo/ligar` em produção (sem trunk ela devolve 503) e mostrar a ligação só no vídeo. Uma endpoint que liga para desconhecidos, no ar durante 12 dias de avaliação, é o tipo de coisa que vira reclamação, não ponto.
- Custo: 20 ligações por dia de até 180 s dá no máximo cerca de 60 min por dia de PSTN e SIP, mais os minutos do agente LiveKit. É baixo, mas sem um limitador persistente o teto zera a cada deploy.
- Na próxima rodada, confira se o `/health` mostra `a68df4e` ou um commit posterior, e se `POST /demo/ligar` deixou de devolver 404.
- A partir de 29/11, nada de pipeline nem Terraform. De 01/12 a 12/12 não pode haver commit (X8). Nesse período, a Demo só pode ser ligada ou desligada pela configuração do ambiente, sem mudar o código.
