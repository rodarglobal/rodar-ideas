# Judge: rodar-backend, 2026-11-30 09:42

Gatilho: push na main de rodar-backend 933556e por lucaslco1. Commit avaliado: 933556e.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~14h17 para 30/11 23h59 · Variação: **0** (era 16/20 em `957486d`)

Desde a rodada anterior (`957486d`) entraram 5 commits e o merge `933556e`: `5c7f770` (blindagem da demo pública), `567aa59` (README), `50ab554` (OCOREN), `a139781` e `558e2c4` (evidence e docs) e `139557e` (fala da ligação só para quem pediu). São 22 arquivos, +703/-56. Os testes de `tests/api/test_demo.py` somam 236 linhas novas, e há 21 testes no arquivo.

- **O que entrou:**
  - Os tetos da demo pública saíram da memória e foram para o Postgres (`servicos/uso_demo.py`, tabela `uso_demo`, migração `20261129_uso_demo`, encadeada em `20261127_seq_ocoren`). Agora há teto por visitante, teto global por hora e por dia e teto de tours simultâneos. Conferir e registrar o uso acontecem sob uma trava só. O livro guarda um HMAC do IP e o número mascarado por 48 h.
  - O IP do visitante agora vem do **fim** do `X-Forwarded-For` (`PROXIES_CONFIAVEIS=2`). Antes vinha do começo, que o próprio cliente escolhe.
  - `POST /demo/sessao` não reinicia a rota enquanto outro visitante a usa (429 por `DEMO_SESSAO_RESERVA_S`). Isso evita que dois jurados apaguem a demonstração um do outro.
  - Ligação da demo (`/demo/ligar`):
    - abre dizendo que é uma demonstração, e o prompt manda encerrar se a pessoa disser que não pediu;
    - a fala de quem atende não vai a evento nem a transcrição: fica na memória por até 10 min e o resumo sai só de doca, previsão e motivo (`resumo_sem_fala`);
    - quem pediu recebe a fala ao vivo pelo canal `fala_demo` do SSE, com uma `chave` comparada em tempo constante. O WebSocket nunca entrega esse canal. Há teste com chave certa, chave errada e sem chave.
  - OCOREN:
    - o nome do arquivo usa a hora de Brasília, igual ao registro 000;
    - a API devolve 409 quando ainda não há ocorrência para o parceiro, sem gastar sequência;
    - `Content-Disposition` passou a ser exposto no CORS.
  - README: a OpenAI Realtime aparece como reserva da voz e como destino do áudio de quem atende. A seção "Simulado" ganhou o item `/demo/*`, e a linha "Demo no ar" aponta para `/demo`, que abre sem login.
  - `voice_agent.py`: tira `<` e `>` do texto do tour para ele não escapar da tag na instrução do modelo.

**Conferido nesta rodada:**
- Li o diff `957486d..933556e` de `backend/app` e do README inteiro, os testes de chave do stream, a cadeia do Alembic e o `CMD` do Dockerfile. A migração roda no boot e numa task separada da CI.
- Às 09h42 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` mostrou `ok` e `banco_ok`, com **`sha: "957486d"`**. O deploy de `933556e` ainda não tinha terminado: o push foi às 09h41.
- Não rodei a suíte: esta CI não tem pytest nem Postgres. Também não abri tour nem ligação, para não gastar crédito nem discar para ninguém.

## Alertas

- **H1, principal e sem mudança: falta provar a voz ao vivo na versão que o júri vai ver.** Nenhuma sessão de voz real foi registrada desde `9e38349`, e este merge mexe na ligação da demo (prompt de abertura, gravação, canal novo). A prova de 29/11 (`evidence/demo-ao-vivo-2026-11-29.md`) é de antes da blindagem. Falta abrir **um** tour e **uma** ligação em `933556e` e registrar o resultado. *Precisa de humano.*
- **Deploy com migração:** o `/health` ainda mostra `957486d`. Se a task de migração da CI falhar, a tabela `uso_demo` não existe e `/demo/sessao`, `/demo/tour` e `/demo/ligar` respondem 500 na hora. Isso derruba a porta de entrada da demo. Esperem o `/health` mostrar `933556e` e chamem `POST /demo/tour` uma vez. Confirmem também que a revisão nova do `voice-agent` mantém 2048/4096.
- **RISCO S5, sem mudança:** o README continua sem o link do vídeo de até 3 min. A linha 38 tem só os tours de 1 min.
- **H2, defeitos novos (pequenos):**
  - Chaves e falas da demo ficam num `dict` em memória do processo (`ligacoes._chaves_demo`, `_falas_demo`). Com mais de uma instância da `api` ou com um reinício no meio da ligação, quem pediu deixa de ver a fala, e a extração de doca e previsão cai para a transcrição gravada, que só tem a marca de fala omitida.
  - `uso_demo.trava` é um `asyncio.Lock` por processo e as consultas dentro dele são síncronas. Com uma instância só, funciona.
  - O ALB ainda aceita tráfego direto, o que fura o teto por visitante. Isso está declarado no README.
- **H2, defeitos herdados que continuam:**
  - o filtro `_FalhaDoProvedor` está no logger e não num handler;
  - `create_task(avisar())` continua sem referência guardada;
  - a `Task` `modelo` fica sem ser aguardada no erro de `/voice/context`;
  - há dois escalonamentos em paralelo na chegada;
  - `LimiteChamadas` continua em memória para as ligações manuais.
- **STATUS desatualizado:** `repos/rodar-backend/STATUS.md` vai até `ba5c80f`. Ele não cita a máquina de 2 vCPU, os tetos no Postgres, a fala da demo fora dos registros nem a ligação real pela Demo, que `evidence/rastreabilidade.md` agora marca como ✅ (CP-3.5.1c). O item 4 do resumo ("ligação ao recebedor nunca é atendida de verdade") continua certo para o modo `rtc`, mas não fala do caminho SIP da demo. Nenhum item marcado **Ok** falta no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. A API HTTPS está no ar (`/health` 200, com banco). A demo ficou mais difícil de quebrar na mão do júri: a rota fica reservada a quem a abriu, os tetos sobrevivem a reinício e a ligação se apresenta como demonstração. Não sobe porque nenhuma sessão de voz foi registrada em `957486d` nem em `933556e`, e o deploy deste merge depende de uma migração nova. Com um tour e uma ligação reais registrados em `evidence/` com `sha: 933556e`, vai a 8. |
| H2 | Implementação técnica | 9 | Mantém. A blindagem é bem feita: os tetos viram dados (`Teto`), o livro de uso guarda só HMAC e número mascarado, o `X-Forwarded-For` é lido do lado certo, o canal com chave usa `compare_digest` e tem teste negativo, a migração é encadeada e o README explica cada variável. Não chega a 10 porque o segredo e a fala da demo ficam em memória por processo, os defeitos herdados de `voice_agent.py` continuam e o limitador manual segue em memória. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta no README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README (`hfoletto/edi-proceda` só como referência) |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. Precisa continuar assim até 15/12 |
| X6 | Sem dado pessoal real | **OK, com ressalva** (era RISCO) | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` e "Carlos Andrade" (`seed.py`, `@rotasul.test`) e "(11) 91234-5678" na mensagem de erro de `demo.py`. O que pesava no RISCO foi tratado: a fala de quem atende não é gravada, a ligação se anuncia como demonstração, o número fica mascarado e o envio do áudio à OpenAI está declarado. A ressalva é que `/auth/sso` continua sem senha e um visitante pode digitar o número de outra pessoa (até 3 por hora, 20 por dia no total) |
| X7/X8 | Prazo e congelamento | OK | main em dia. De 01/12 a 12/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada |
| Mocks e terceiros | Declarados no README | OK | OpenAI Realtime, trunk SIP do Twilio e `/demo/*` agora estão declarados |
| Link da demo | README | OK | `rodar-web-beta.vercel.app/demo` (sem login) e a API no CloudFront (200, ainda em `957486d`) |
| Link do vídeo | README | RISCO | Ausente. Os tours de 1 min não substituem o vídeo de até 3 min |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 3 RISCOS.**
- Deram OK: X1 (22/11), X4 (público, não é fork), X3 (LICENSE), X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example`, `settings.py`, `seed.py` e na mensagem de exemplo de `demo.py`. Conferi e todos são fictícios.
- RISCO Prazo: faltam 14h17 para 30/11 23h59.

## Maior retorno

1. **Provar a voz em `933556e` e registrar a prova.**
   - Esperem o `/health` mostrar `933556e`. Confirmem que a migração rodou com um `POST /demo/tour` que não devolva 500, e que o `voice-agent` está com 2048/4096.
   - Façam um tour e uma ligação de `/demo/ligar` para o celular de alguém do time.
   - Registrem em `evidence/` o `sha`, o modelo usado (Gemini ou reserva), a doca, a previsão, a despedida e que a fala apareceu na tela de quem pediu.
   - **H1 7→8 = +1.**
2. **Um commit só de README até a tarde de 30/11.**
   - Ponham o link do vídeo de até 3 min na tabela "Para o júri".
   - Na linha "Ver sem instalar nada", acrescentem o link de `evidence/demo-ao-vivo-2026-11-29.md` e o da prova do item 1.
   - **S5 RISCO→OK.** É o único item que ameaça a submissão.
3. **Congelar o código daqui até o prazo.**
   - Só mexam se a prova do item 1 falhar. Cada merge deste dia muda a demo que o júri abre e reinicia o deploy.
   - Se sobrar tempo, cabe uma correção pequena com teste: guardar a chave da demo no banco (hash, na própria `LigacaoRecebedor`) em vez de num `dict` em memória.
   - **Protege H2 9 e H1 7.**

## Observações

- A reserva da rota para o visitante que abriu a sessão (`sessao_de_outro_visitante`) é a mudança desta rodada que mais conversa com o júri: vários jurados podem abrir a demo na mesma hora. Mesmo assim, o segundo jurado recebe um 429 com uma mensagem em português. Vale conferir se o `rodar-web` mostra essa mensagem de forma clara e não como um erro genérico. Isso não foi conferido aqui.
- A decisão de não gravar a fala de quem atende, guardando só os campos extraídos, merece uma linha em `decisoes.md` via `/registrar`. É um bom argumento de LGPD para o pitch.
- Com 20 ligações por dia no total, se o tráfego da avaliação esgotar o teto, o júri recebe 429. Ajustem pela variável de ambiente na AWS, que não exige commit e por isso não esbarra no X8, se o custo permitir.
