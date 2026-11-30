# Judge: rodar-backend, 2026-11-30 19:10

Gatilho: push na main de rodar-backend 03f5f28 por HenryFacens. Commit avaliado: 03f5f28.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~4h49 para 30/11 23h59 · Variação: **0** (era 16/20 em `6c01e0f`)

Desde a rodada anterior (`6c01e0f`) entraram só commits de README: `84aafde`, `dea8f19`, `f077ab3` e `cb61438`, com os merges `08d97b2`, `38a12ea`, `462ff91` e `03f5f28`. No total, 1 arquivo, +21/-13. `git diff 6c01e0f 03f5f28 -- backend` está vazio: o código avaliado é o mesmo das duas rodadas anteriores.

- **O que entrou no README:**
  - uma tabela de repositórios no topo, com o `rodar-keycloak` como "auxiliar, protótipo pendente" (não ligado à demo e sem validação de token no backend, o que está declarado);
  - a contagem de testes passou para 839 no total, com 515 no backend, o que bate com a última suíte conferida;
  - a frase "Em uma frase" ficou mais longa (duas ideias numa linha só);
  - os links da API apontam para `/docs`;
  - a seção AWS diz agora `twilio_configurado: true` e `sip_configurado: true`, em vez do "placeholder" que estava desatualizado. Isso **confere** com o `/health` de agora;
  - saíram do README o ID da conta AWS, o nome da empresa e o usuário IAM de deploy (ver *Observações*: continuam em `infra/`).

**Conferido nesta rodada (19h11 -03):**
- `GET https://d3fy4m7zwukr3x.cloudfront.net/health`: `ok`, `banco_ok`, `sha: "462ff91"`, `twilio_configurado`, `sip_configurado`, `demo_ligacao` e `ligar_recebedor_na_aproximacao` todos `true`. O deploy de `03f5f28` provavelmente ainda estava rodando; o código de `462ff91` é igual ao de `03f5f28`.
- `rodar-web-beta.vercel.app/home` e `/dashboard/mobile-demo` responderam 200. É só o código HTTP: não abri a interface.
- `evidence/` não mudou desde `558e2c4`.
- Não rodei a suíte, porque esta CI não tem pytest nem Postgres. Também não abri tour nem ligação, para não gastar crédito nem ligar para ninguém.

## Alertas

- **H1, principal e sem mudança: falta provar a voz ao vivo na versão que o júri vai ver.** Nenhuma sessão de voz real foi registrada em código igual ou posterior a `933556e`, que é a blindagem com o prompt de abertura novo e o canal `fala_demo`. A prova de 29/11 é anterior. O `STATUS.md` diz que às 09h08 a OpenAI ainda respondia `credit_balance_exhausted` e que o crédito novo não foi conferido. Se os dois provedores estiverem sem crédito, o júri vê a mensagem `voz_indisponivel` em vez do agente. *Precisa de humano.*
- **RISCO S5, sem mudança:** o README continua sem o link do vídeo de até 3 min. A linha 59 tem só o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O topo diz que o vídeo está no `rodar-web`, o que reduz o risco se o link estiver lá. Faltam menos de 5h.
- **H2, defeitos que continuam (pequenos):**
  - a chave e a fala da demo ficam em memória (`_chaves_demo`, `_falas_demo`);
  - `uso_demo.trava` é um lock por processo;
  - o ALB aceita tráfego direto (está declarado);
  - `create_task(avisar())` não guarda referência;
  - há dois escalonamentos em paralelo na chegada;
  - `LimiteChamadas` continua em memória.
- **STATUS desatualizado (sem mudança):** o topo de `repos/rodar-backend/STATUS.md` diz `8988bcc` e não cobre os commits de README de 30/11 à tarde. Nenhum item marcado **Ok** falta no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. A API HTTPS está no ar com banco, telefonia e ligação da demo ligadas (`/health` às 19h11), com tetos persistentes e reserva de sessão para vários jurados ao mesmo tempo. Não sobe porque ninguém registrou voz real no código atual, e o crédito do provedor de reserva não foi conferido. Com um tour e uma ligação no `sha` atual registrados em `evidence/`, vai a 8. |
| H2 | Implementação técnica | 9 | Mantém, porque o código não mudou. As camadas estão separadas (`dominio`, `servicos`, `infra`). São 515 testes, e a CI faz lint, testes, migração numa task separada e deploy travado por `:sha`. As migrações Alembic estão encadeadas e a infra é OpenTofu. O README explica cada variável e declara o que é simulado e o que vem de terceiros. Não chega a 10 por causa do estado em memória por processo e dos defeitos herdados listados acima. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta neste README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Repositório criado em 22/11/2026, com o primeiro commit às 05h42 |
| X2 | Sem código anterior não público | OK, precisa de humano | Está declarado no README: `hfoletto/edi-proceda` entra só como referência |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. Precisa continuar assim até 15/12 |
| X6 | Sem dado pessoal real | OK, com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`), "Carlos Andrade", `+5511900000001` e `carlos@rotasul.test` (`seed.py:36`, `:105`) e o exemplo em `demo.py:144`. Ressalva: na ligação da demo, o visitante digita qualquer número. Há tetos de uso, aviso de demonstração e a fala de quem atende não é gravada |
| X7/X8 | Prazo e congelamento | OK | A main está em dia com o remoto. De 01/12 a 12/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada. O ID da conta AWS não é segredo (ver *Observações*) |
| Mocks e terceiros | Declarados no README | OK | LiveKit, Gemini, OpenAI, Twilio SIP, `/demo/*` e o Keycloak como protótipo estão declarados |
| Link da demo | README | OK | `rodar-web-beta.vercel.app` (200) e a API no CloudFront (200, com banco) |
| Link do vídeo | README | RISCO | Ausente, só o comentário na linha 59. O README remete ao `rodar-web` |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 3 RISCOS.**
- Deram OK: X1 (22/11), X4 (público, não é fork), X3 (LICENSE) e X7/X8 (main em dia). O README tem instruções, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `settings.py:46`, `seed.py:36`, `seed.py:105` e `demo.py:144`. Conferi, e todos são fictícios.
- RISCO Prazo: faltam 4h49 para 30/11 23h59.

## Maior retorno

1. **Provar a voz no `sha` atual e registrar a prova, antes das 23h59.**
   - Confiram primeiro o crédito do LiveKit Inference e da OpenAI.
   - Abram um tour em `/dashboard/mobile-demo` e façam uma ligação de `/demo/ligar` para o celular de alguém do time.
   - Registrem em `evidence/` o `sha` do `/health`, o modelo usado, a doca, a previsão, a despedida e se a fala apareceu na tela.
   - **H1 7→8 = +1.**
2. **Pôr o link do vídeo de até 3 min no README.**
   - Troquem o comentário da linha 59 por uma linha na tabela "Para o júri". Pode ir no mesmo commit do item 1.
   - **S5 RISCO→OK.** É o único item deste repo que ameaça a submissão.
3. **Não mexer mais no código até o prazo e garantir o deploy final.**
   - Cada merge reinicia `api` e `voice-agent` e pode repetir o ciclo de processos mortos de 30/11 de manhã.
   - Só commitem README e `evidence/`. Depois do último push, confiram que o `/health` mostra o `sha` final.
   - Depois das 23h59, nada até 12/12 (X8). Se for preciso, os tetos e o crédito se ajustam na AWS, sem commit.
   - **Protege H1 7 e H2 9.**

## Observações

- **A limpeza dos dados da conta AWS ficou pela metade.** O `cb61438` tirou do README o ID da conta, o nome da empresa e o usuário IAM de deploy. Mas eles continuam em `infra/README.md` (linhas 3, 10, 85, 109 e 174), `infra/envs/dev/variables.tf:20-22`, `terraform.tfvars.example` e `migrar.sh`, e também no histórico do git. O ID da conta não é credencial e não afeta nenhum eliminatório. Só que um jurado que leia o README e depois abra `infra/` vê a inconsistência. Se o objetivo era não expor de quem é a conta, isso não se resolve sem reescrever o histórico, o que as regras do time proíbem. Não vale um commit a 5h do prazo. Não afeta a nota.
- A frase "Em uma frase" agora junta duas frases. Para um júri sem ninguém de logística, a versão curta anterior ("avisa o recebedor antes da chegada, conta a estadia e só chama a central quando alguém precisa decidir") era mais fácil de ler. Pesa em H4, que se avalia no projeto.
- O Keycloak aparece como "protótipo pendente" na tabela. É honesto, mas chama atenção para algo que não funciona. Como está declarado, não pesa contra H1 deste repo.
- O teto de 20 ligações por dia pode se esgotar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit.
