# Judge: rodar-backend, 2026-11-29 23:15

Gatilho: push na main de rodar-backend 51ae3c5 por HenryFacens. Commit avaliado: 51ae3c5.

**Nota do repo: 17 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~24h45 para 30/11 23h59 · Variação: **0** (era 17/20 em `9e38349`)

Desde a rodada anterior (`9e38349`) entraram 2 commits: `19d6242` docs(evidence) e o merge `51ae3c5`. O diff tem um arquivo só, `evidence/demo-ao-vivo-2026-11-29.md` (+63 linhas), e **nenhuma mudança de código**. É o item 2 do *Maior retorno* anterior, cumprido pela metade:
- **Feito: a demo pública foi provada com ligação real.** Uma pessoa fez o tour na Vercel (`rodar-web` `033c898`) contra a AWS. A prova tem duas ligações SIP reais (53 e 54), com doca e previsão registradas pela ferramenta (`1` / `em 20 minutos`, `2` / `às 5 horas`), status `respondida`, despedida do agente e queda da ligação **≈1,7 s e ≈1,8 s** depois do "até mais". Os dados saíram do CloudWatch e do banco. O registro cita as versões no ar (`ba5c80f`, task definitions `:23`/`:21`) e o modelo que atendeu (`gpt-live-1` pela reserva, porque o LiveKit Inference respondeu 429). É o melhor registro que este repo já teve: dá para conferir e virar cena do vídeo.
- **Faltou: a versão provada não é a que está no ar.** As ligações rodaram em `ba5c80f`, antes do gateway assinado. O próprio arquivo diz que "a assinatura `x-avisai-voz` entre o worker e a api não foi exercitada ao vivo". O caso "alô, tchau" também não foi testado ao vivo.
- **Também honesto:** a fala ao motorista ficou `entregue: false`, porque no tour não há sessão do motorista aberta, e as ligações de 22:20 a 22:43 travaram por um 404 do stream, um defeito do `rodar-web` (barra dupla na URL). O número de telefone aparece mascarado (`+55•••••`).

**Por que não sobe:** o H1 9 pedia a prova **da versão que o júri vai ver**. Hoje o júri vê `9e38349`, e o caminho de voz dessa versão depende de um HMAC que ninguém exercitou numa sessão real. Isso segura o H1 em 8 com margem: se o segredo divergir entre api e worker, o agente entra mudo. H2 não muda, porque não houve código novo.

**Conferido nesta rodada:**
- Li o diff `9e38349..51ae3c5` (só o arquivo de evidência) e o README nas linhas 28, 36-44, 62, 74-77, 131, 338-340, 448 e 461.
- Às 23h14 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok`, `banco_ok`, `llm_upstream`, `livekit_configurada`, `twilio_configurado` e `auth_obrigatoria` em `true`, com **`sha: "9e38349"`** (o deploy da correção terminou). `51ae3c5` só tem documentação. `recebedor_modo` segue `"rtc"`, e a ligação do tour usa `sip` pelo `/demo/ligar`.
- Não rodei a suíte (esta CI não tem pytest nem Postgres). Não abri tour nem ligação, porque gastam crédito e ligam para números reais.

## Alertas

- **H1, principal: nenhuma sessão de voz passou por `9e38349`, a versão no ar.** O gateway assinado é tudo ou nada: se api e worker não tiverem o mesmo `AUTH_SEGREDO`, toda chamada do worker volta 401 e o agente fica mudo, sem contexto e sem ferramentas. Na AWS os dois leem o mesmo segredo e `auth_obrigatoria=true`, então o risco é baixo, mas ainda não foi provado. Correção: **um** tour igual ao de 22:55 (uma ligação basta), registrado no mesmo arquivo com `sha 9e38349`.
- **RISCO (S5), sem mudança:** o README continua sem o link do vídeo de até 3 min. O placeholder ainda está na linha 44.
- **Declaração incompleta, sem mudança e agora contradita pela própria evidência:** o arquivo novo prova que a voz da demo é `gpt-live-1` na OpenAI. Mesmo assim, o README fala só em Gemini Live nas linhas 28, 62, 74, 77, 131, 338, 340 e 461, e "Serviços externos" (linha 76) não cita a OpenAI Realtime/GPT-Live como destino do áudio. Só a linha 448 menciona a reserva. Um jurado de dados/ML que leia o README e depois a evidência vai ver a contradição. O trunk SIP e `/demo/*` continuam fora de "Simulado / pré-existente".
- **Evidência não ligada:** a linha 38 do README ("Ver sem instalar nada") aponta para `evidence/validacao.md` (`8b303db`), mas não para `evidence/demo-ao-vivo-2026-11-29.md`. A melhor prova de H1 do repo está escondida.
- **RISCO (X6 e abuso), sem mudança:** `/demo/ligar` disca para números digitados por quem tem um token de `/auth/sso`, que não pede senha, e a voz de quem atende vai à OpenAI sem isso estar declarado. Na evidência, o número aparece mascarado, como deve ser.
- **RISCO (H1 na avaliação e custo), sem mudança:** o LiveKit Inference está sem crédito (429), então toda a voz da avaliação depende do saldo da chave OpenAI. `_ip()` confia em `X-Forwarded-For[0]`, `/demo/tour` e `/demo/ligar` não têm teto global e o limitador fica em memória. Alarme de gasto: precisa de humano.
- **H2, herdados:** `/v1/chat/completions` sem assinatura (declarado), `chamados.monitorar` em paralelo com `loop_escalonamento`, `nao_atendida` cobrindo também "atendeu e não respondeu", `twilio_atendida` ambíguo, 5e em 3/4.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `eb2109e` e não cita `88c1760` (despedida), `14b26c6` (gateway assinado) nem esta evidência. Também diz que o painel não mostra o link do recebedor e que a ligação "nunca é atendida de verdade" (item 4 do Resumo), mas as ligações 53 e 54 foram atendidas em modo `sip` pelo tour. Não há item **Ok** que falte no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mantém, agora com prova pública. A demo HTTPS está no ar (`/health` 200 com banco, LLM e LiveKit, `sha 9e38349`), e `evidence/demo-ao-vivo-2026-11-29.md` mostra duas ligações reais em que o recebedor diz doca e previsão, o backend grava o que ele disse e o agente se despede e desliga em menos de 2 s. O 9 não vem porque a prova é de `ba5c80f`: a versão no ar mudou o caminho de voz (HMAC) e nenhuma sessão passou por ela. Também pesam a voz dependendo de um modelo reserva por falta de crédito e a fala ao motorista não entregue no tour. |
| H2 | Implementação técnica | 9 | Mantém, porque não houve código novo. A evidência reforça a observabilidade: o registro foi montado só com logs do CloudWatch, `GET /ligacoes` e `/eventos`, com o `sha` nas task definitions, e isso mostra que a operação é rastreável. Fica abaixo de 10 pelo IP confiado ao cliente, pelo limitador em memória, pelos dois mecanismos de escalonamento em paralelo e pela falha silenciosa quando o segredo diverge. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **17/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público, não é fork |
| X6 | Sem dado pessoal real | **RISCO** | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:40`), `+5511900000001` (`seed.py:36`), e `demo.py:128` é texto de exemplo. A evidência nova mascara o número real. O risco está no comportamento: `/demo/ligar` disca para números de terceiros e a voz vai à OpenAI sem declaração |
| X7/X8 | Prazo e congelamento | OK | main em dia. A partir de 01/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada |
| Mocks e terceiros | Declarados no README | OK, com ressalva | OpenAI Realtime/GPT-Live fora de "Serviços externos", e o README fala só em Gemini Live, contra a evidência. Trunk SIP e `/demo/*` fora de "Simulado / pré-existente" |
| Link da demo | README | OK | Painel na Vercel e API no CloudFront (200, `9e38349`) |
| Link do vídeo | README | RISCO | Ausente (placeholder na linha 44) |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 2 RISCOS.** Somando o RISCO X6 que vem do comportamento do `/demo/ligar`, esta rodada fecha com **3 RISCOS**.
- Deram OK: X1 (22/11), X4, X3, X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `settings.py:40` e `seed.py:36`, mais o exemplo em `demo.py:128`. Conferi e são fictícios.

## Maior retorno

1. **Uma ligação real em `9e38349`, acrescentada ao arquivo de evidência.**
   - Faça o mesmo tour de 22:55, com uma ligação só, e anote o `sha`, a doca e a previsão, a despedida e o tempo até cair. Se der, registre também um "alô, tchau" que termine `nao_atendida`.
   - **H1 8→9 = +1.** Também prova que o HMAC não deixou a voz muda, que hoje é o maior risco para a cena principal do vídeo.
2. **README alinhado ao que está no ar, num commit só de documentação, até a tarde de 30/11.**
   - Coloque o link do vídeo na linha 44 e o link de `evidence/demo-ao-vivo-2026-11-29.md` na linha 38.
   - Cite a OpenAI GPT-Live em "Serviços externos" (linha 76) como o modelo que atende hoje, e ajuste as linhas 28, 62 e 131. Acrescente `/demo/*` e o trunk SIP em "Simulado / pré-existente".
   - **S5 RISCO→OK** e protege H2 9 contra a contradição entre README e evidência. É o item mais barato e o único que pode custar a submissão.
3. **Congelar o código de voz já.**
   - Depois do item 1, só documentação. Se o item 1 achar defeito, faça só a correção mínima, com teste, e repita o item 1.
   - Confira o saldo da chave OpenAI e ponha um alarme de gasto, porque o LiveKit Inference está sem crédito e toda a avaliação passa pela reserva.
   - **Protege H1 8 e H2 9** nos 12 dias congelados (X8). Sem saldo, a demo fica muda e o júri avalia só pelo vídeo (item 7.3).

## Observações

- A evidência nova é exemplar: diz que as ligações foram em `ba5c80f`, não em `9e38349`, e registra a fala ao motorista não entregue e as tentativas que travaram no 404. Falta repetir a mesma prova com a versão no ar.
- A cena das ligações 53 e 54 ("Doca 1 daqui 20 minutos tá livre", e o agente confirma e desliga) explica o produto para um júri sem gente de logística melhor do que qualquer tabela. Usem no vídeo.
- Exponham no `/health` qual modelo de voz está ativo (Gemini ou reserva), para que a ida da voz à OpenAI apareça na demo e não só no log.
- Deixem documentado no `infra/README.md` como desligar o tour e o `/demo/ligar` só pela configuração. De 01/12 a 12/12 não pode haver commit (X8).
