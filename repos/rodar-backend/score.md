# Judge: rodar-backend, 2026-11-30 16:51

Gatilho: push na main de rodar-backend 8dcf944 por HenryFacens. Commit avaliado: 6c01e0f.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~7h08 para 30/11 23h59 · Variação: **0** (era 16/20 em `933556e`)

Desde a rodada anterior (`933556e`) entraram só commits de README: `2a2a8eb`, `e9cd10b`, `0d729ed`, `0fce611` e `11dbad4`, com os merges `8988bcc`, `2deeb15`, `d53739f`, `8dcf944` e `6c01e0f`. No total, 1 arquivo, +18/-7. `git diff 933556e 6c01e0f -- backend` está vazio: o código avaliado é o mesmo da rodada anterior.

- **O que entrou no README:**
  - uma frase de apresentação no topo e um aviso de que o `rodar-web` é o repositório principal da submissão, com o link "Comece por aqui";
  - a tabela de repositórios agora começa pelo `rodar-web`, cita o time completo (Henry, Lucas, Jeferson e Eduardo) e põe o backend com Lucas e Eduardo;
  - a linha "Demo no ar" aponta para `/home`, `/dashboard` (com o seletor DEMO / LIVE) e `/dashboard/mobile-demo`;
  - o "Histórico" e a linha da licença deixaram de citar o hackathon UNMUTE by Agora (ver *Observações*).

**Conferido nesta rodada:**
- Às 16h51 (-03), o `/health` em `https://d3fy4m7zwukr3x.cloudfront.net/health` respondeu `ok`, `banco_ok` e **`sha: "d53739f"`**. O código de `d53739f` é igual ao de `6c01e0f`, porque depois dele só mudou o README. Assim, o deploy da blindagem (`933556e`) está no ar com banco, e a migração `uso_demo` passou: **o alerta de deploy com migração da rodada anterior sai.** O `/docs` responde 200.
- `rodar-web-beta.vercel.app` respondeu 200 em `/home`, `/dashboard`, `/dashboard/mobile-demo` e `/demo`. É só o código HTTP: não abri a interface.
- `evidence/` não mudou desde `558e2c4`. Não há prova de voz ao vivo em código igual ou posterior a `933556e`.
- Não rodei a suíte: esta CI não tem pytest nem Postgres. Também não abri tour nem ligação, para não gastar crédito nem discar para ninguém.

## Alertas

- **H1, principal e sem mudança: falta provar a voz ao vivo na versão que o júri vai ver.** O deploy está em dia, mas nenhuma sessão de voz real foi registrada depois da blindagem. A prova de 29/11 (`evidence/demo-ao-vivo-2026-11-29.md`) é de antes do prompt de abertura novo e do canal `fala_demo`. Falta abrir **um** tour e **uma** ligação no `sha` atual e registrar o resultado. *Precisa de humano.*
- **RISCO S5, sem mudança:** o README continua sem o link do vídeo de até 3 min. A linha 51 tem só o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O aviso do topo diz que o vídeo está no `rodar-web`, o que reduz o risco se o link estiver lá. Mesmo assim, faltam 7h.
- **H2, defeitos que continuam (pequenos):**
  - a chave e a fala da demo ficam num `dict` em memória (`ligacoes._chaves_demo`, `_falas_demo`);
  - `uso_demo.trava` é um `asyncio.Lock` por processo;
  - o ALB aceita tráfego direto (está declarado);
  - o filtro `_FalhaDoProvedor` está no logger e não num handler;
  - `create_task(avisar())` continua sem referência guardada;
  - a `Task` `modelo` não é aguardada no erro de `/voice/context`;
  - há dois escalonamentos em paralelo na chegada;
  - `LimiteChamadas` continua em memória.
- **STATUS desatualizado (sem mudança):** `repos/rodar-backend/STATUS.md` vai até `ba5c80f`. Ele não cita a blindagem da demo (tetos no Postgres, reserva de sessão, fala fora dos registros) nem a ligação real pela Demo. Nenhum item marcado **Ok** falta no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. A API HTTPS está no ar com banco, no código atual (`sha` `d53739f`, igual a `6c01e0f`), e a migração da blindagem passou. A demo resiste a vários jurados ao mesmo tempo (sessão reservada, tetos persistentes). Não sobe porque nenhuma sessão de voz foi registrada depois da blindagem, e a voz é o que o júri mais vai testar. Com um tour e uma ligação reais em `evidence/`, no `sha` atual, vai a 8. |
| H2 | Implementação técnica | 9 | Mantém. O código não mudou. Camadas separadas (`dominio`, `servicos`, `infra`), mais de 500 testes, CI com migração em task separada, Alembic encadeado e tetos tratados como dados. O README explica cada variável e declara o que é simulado. Não chega a 10 por causa do estado em memória por processo e dos defeitos herdados de `voice_agent.py` listados acima. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta neste README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README (`hfoletto/edi-proceda` só como referência). O "Histórico" continua dizendo que todo o histórico está no repo e que nada é anterior a 04/11 21h |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. Precisa continuar assim até 15/12 |
| X6 | Sem dado pessoal real | OK, com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` e "Carlos Andrade" (`seed.py:36`, `carlos@rotasul.test`) e o número de exemplo na mensagem de `demo.py:144`. A ressalva continua: `/auth/sso` é sem senha e um visitante pode digitar o número de outra pessoa na ligação da demo, com tetos e com o aviso de demonstração |
| X7/X8 | Prazo e congelamento | OK | main em dia. De 01/12 a 12/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada |
| Mocks e terceiros | Declarados no README | OK | LiveKit, Gemini, OpenAI Realtime, Twilio SIP e `/demo/*` estão declarados |
| Link da demo | README | OK | `rodar-web-beta.vercel.app` (`/home`, `/dashboard`, `/dashboard/mobile-demo`, todos 200) e a API no CloudFront (200, com banco) |
| Link do vídeo | README | RISCO | Ausente, só o comentário na linha 51. O README remete ao `rodar-web` |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 3 RISCOS.**
- Deram OK: X1 (22/11), X4 (público, não é fork), X3 (LICENSE), X7/X8 (main em dia) e o README com instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `settings.py:46`, `seed.py:36` e `demo.py:144`. Conferi, e todos são fictícios.
- RISCO Prazo: faltam 7h08 para 30/11 23h59.

## Maior retorno

1. **Provar a voz no `sha` atual e registrar a prova, nas próximas horas.**
   - Façam um tour na demo do app e uma ligação de `/demo/ligar` para o celular de alguém do time.
   - Registrem em `evidence/` o `sha` do `/health`, o modelo usado, a doca, a previsão, a despedida e que a fala apareceu na tela de quem pediu.
   - **H1 7→8 = +1.**
2. **Pôr o link do vídeo de até 3 min no README antes das 23h59.**
   - Troquem o comentário da linha 51 por uma linha na tabela "Para o júri" e incluam o link da prova do item 1 em "Ver sem instalar nada". Pode ser no mesmo commit do item 1.
   - **S5 RISCO→OK.** É o único item deste repo que ameaça a submissão.
3. **Não mexer mais no código até o prazo.**
   - Cada merge reinicia o deploy que o júri vai abrir. Só commitem README e `evidence/`. Depois das 23h59, nada até 12/12 (X8).
   - **Protege H1 7 e H2 9.**

## Observações

- O commit `2a2a8eb` ("README só pelo Hack Brasil 2026") tirou do "Histórico" a menção ao hackathon UNMUTE by Agora (21–22/11), mas manteve as tags `v1.0-entrega` a `v1.3-entrega`, agora descritas como "versões de 22/11/2026". O `HACKATHON.md` não proíbe levar adiante um projeto de outro evento, e as datas continuam dentro do X1. Mas um jurado que veja as tags `-entrega` sem a explicação pode desconfiar. A versão anterior, que dizia de onde o projeto veio, era mais transparente e não custava nada. Não afeta a nota.
- O topo do README agora manda o júri para o `rodar-web`. Isso ajuda a navegação, mas só vale se o `rodar-web` tiver mesmo o vídeo e a "Comece por aqui" em dia. Isso não foi conferido aqui (modo repositório).
- A decisão de não gravar a fala de quem atende ainda não está em `decisoes.md`. Vale um `/registrar` hoje, que é no `rodar-ideas` e não esbarra no congelamento dos repositórios de código.
- O teto de 20 ligações por dia pode se esgotar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit.
