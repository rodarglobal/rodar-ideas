# Judge: rodar-backend, 2026-11-30 19:40

Gatilho: push na main de rodar-backend cf667a3 por HenryFacens. Commit avaliado: cf667a3.

**Nota do repo: 16 / 20** (H1+H2) · Eliminatórios: 0 FALHAS, 3 RISCOS · Prazo: faltam ~4h19 para 30/11 23h59 · Variação: **0** (era 16/20 em `03f5f28`)

Desde a rodada anterior (`03f5f28`) entraram `265e0cd` e o merge `cf667a3`: 8 arquivos, +23/-21, todos de infra e documentação (`infra/README.md`, `infra/bootstrap/variables.tf`, `infra/envs/dev/{variables,versions,database}.tf`, `terraform.tfvars.example`, um comentário em `.github/workflows/ci.yml` e uma frase em `evidence/validacao.md`). `git diff 03f5f28 cf667a3 -- backend` está vazio: o código da API e do agente de voz é o mesmo das três rodadas anteriores.

- **O que mudou:**
  - o ID da conta AWS saiu de todos os arquivos versionados (`grep` sem nenhuma ocorrência). `account_id` ficou sem default e passa por `TF_VAR_account_id`, e o bucket do state vai por `tofu init -backend-config=...`. Os dois estão documentados em `infra/README.md` ("Como aplicar");
  - o nome da empresa saiu dos comentários e descrições ("conta AWS de desenvolvimento", "conta do time");
  - a mudança em `ci.yml` é só um comentário. O deploy usa `vars.ECR_REPOSITORY` e segredos do GitHub, e não depende do `account_id` removido, então o pipeline não deve quebrar.
- Isso fecha a *Observação* da rodada anterior ("limpeza pela metade") no estado atual dos arquivos. O histórico do git continua com o ID (ver *Observações*).

**Conferido nesta rodada (19h40 -03):**
- `GET https://d3fy4m7zwukr3x.cloudfront.net/health`: `ok`, `banco_ok`, `sha: "03f5f28"`, `twilio_configurado`, `sip_configurado`, `demo_ligacao`, `auth_obrigatoria` e `ligar_recebedor_na_aproximacao` todos `true`. O deploy de `cf667a3` provavelmente ainda estava rodando. O código é igual, então isso não muda a nota, mas o `sha` final precisa ser conferido.
- `rodar-web-beta.vercel.app/home` respondeu 200 (só o código HTTP).
- Não rodei a suíte, porque esta CI não tem pytest nem Postgres. Não consegui ler o estado da CI (`gh` sem token neste job). Não abri tour nem ligação.

## Alertas

- **H1, principal e sem mudança: falta provar a voz ao vivo na versão que o júri vai ver.** Nenhuma sessão de voz real foi registrada em código igual ou posterior a `933556e` (prompt de abertura novo e canal `fala_demo`). O `STATUS.md` diz que às 09h08 a OpenAI respondia `credit_balance_exhausted` e que o crédito novo não foi conferido. Se os dois provedores estiverem sem crédito, o júri vê `voz_indisponivel` em vez do agente. *Precisa de humano.*
- **RISCO S5, sem mudança:** o README continua sem o link do vídeo de até 3 min. A linha 59 tem só o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O topo (linha 8) manda o júri ao `rodar-web`, o que reduz o risco se o link estiver lá. Faltam ~4h19.
- **Deploy de `cf667a3` não confirmado:** o `/health` ainda mostrava `03f5f28` às 19h40. Como não há diff em `backend/`, o risco é baixo. Mesmo assim, conferir que o deploy fechou verde e que `api` e `voice-agent` não entraram no ciclo de processos mortos de 30/11 de manhã.
- **H2, defeitos que continuam (pequenos):**
  - a chave e a fala da demo ficam em memória (`_chaves_demo`, `_falas_demo`);
  - `uso_demo.trava` é um lock por processo;
  - o ALB aceita tráfego direto (declarado);
  - `create_task(avisar())` não guarda referência;
  - há dois escalonamentos em paralelo na chegada;
  - `LimiteChamadas` continua em memória.
- **STATUS desatualizado (sem mudança):** o topo de `repos/rodar-backend/STATUS.md` diz `8988bcc` e não cobre os commits de README e infra de 30/11 à tarde. Nenhum item marcado **Ok** falta no código.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 7 | Mantém. A API HTTPS está no ar com banco, telefonia e ligação da demo ligadas (`/health` às 19h40), com tetos persistentes e reserva de sessão para vários jurados ao mesmo tempo. Não sobe porque ninguém registrou voz real no código atual, e o crédito do provedor de reserva não foi conferido. Com um tour e uma ligação no `sha` atual registrados em `evidence/`, vai a 8. |
| H2 | Implementação técnica | 9 | Mantém. O código não mudou. As camadas estão separadas (`dominio`, `servicos`, `infra`). São 515 testes, e a CI faz lint, testes, migração numa task separada e deploy travado por `:sha`. As migrações Alembic estão encadeadas e a infra é OpenTofu, agora sem ID de conta fixo e com o modo de passar o ID documentado. Não chega a 10 por causa do estado em memória por processo e dos defeitos listados acima. |
| H3 | Impacto | avaliado no projeto | Não pontuado aqui. |
| H4 | Comunicação | avaliado no projeto | Não pontuado aqui. O link do vídeo falta neste README. |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Público, criado depois de 04/11 21h, sem fork | OK | Primeiro commit em 22/11/2026 |
| X2 | Sem código anterior não público | OK, precisa de humano | Declarado no README: `hfoletto/edi-proceda` entra só como referência |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork. Precisa continuar assim até 15/12 |
| X6 | Sem dado pessoal real | OK, com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`, `infra/envs/dev/ecs.tf:23`), "Carlos Andrade", `+5511900000001` e `carlos@rotasul.test` (`seed.py:36`) e o exemplo em `demo.py:144`. Ressalva: na ligação da demo, o visitante digita qualquer número. Há tetos, aviso de demonstração e a fala de quem atende não é gravada |
| X7/X8 | Prazo e congelamento | OK | A main está em dia. De 01/12 a 12/12, nenhum commit |
| Segredo no git | — | OK | Nenhum `.env` nem credencial versionada. O ID da conta saiu dos arquivos atuais |
| Mocks e terceiros | Declarados no README | OK | LiveKit, Gemini, OpenAI, Twilio SIP, `/demo/*` e o Keycloak como protótipo estão declarados |
| Link da demo | README | OK | `rodar-web-beta.vercel.app` (200) e a API no CloudFront (200, com banco) |
| Link do vídeo | README | RISCO | Ausente, só o comentário na linha 59. O README remete ao `rodar-web` |

Saída resumida de `sh scripts/check-rules.sh ../rodar-backend`:
- **0 FALHAS e 3 RISCOS.**
- Deram OK: X1 (22/11), X4 (público, não é fork), X3 (LICENSE) e X7/X8 (main em dia). O README tem execução, dependências, demo HTTPS, simulado e terceiros. Nenhum `.env` nem credencial versionados.
- RISCO S5: o README não tem o link do vídeo de até 3 min.
- RISCO X6: telefones em `.env.example:43`, `settings.py:46`, `seed.py:36` e `demo.py:144`. Conferi, e todos são fictícios.
- RISCO Prazo: faltam 4h19 para 30/11 23h59.

## Maior retorno

1. **Provar a voz no `sha` atual e registrar a prova, antes das 23h59.**
   - Confiram primeiro o crédito do LiveKit Inference e da OpenAI.
   - Abram um tour em `/dashboard/mobile-demo` e façam uma ligação de `/demo/ligar` para o celular de alguém do time.
   - Registrem em `evidence/` o `sha` do `/health`, o modelo usado, a doca, a previsão, a despedida e se a fala apareceu na tela.
   - **H1 7→8 = +1.**
2. **Pôr o link do vídeo de até 3 min no README.**
   - Troquem o comentário da linha 59 por uma linha na tabela "Para o júri", no mesmo commit do item 1.
   - **S5 RISCO→OK.** É o único item deste repo que ameaça a submissão.
3. **Parar de mexer em infra e código até o prazo, e garantir o deploy final.**
   - Cada merge reinicia `api` e `voice-agent`. A limpeza de identificadores está feita: não vale outra rodada dela.
   - Só commitem README e `evidence/`. Depois do último push, confiram que o `/health` mostra o `sha` final (agora ainda `03f5f28`).
   - Depois das 23h59, nada até 12/12 (X8). Tetos e crédito se ajustam na AWS, sem commit.
   - **Protege H1 7 e H2 9.**

## Observações

- **O ID da conta AWS continua no histórico do git** (commits até `03f5f28`). Isso não se resolve sem reescrever o histórico, o que as regras do time proíbem. Restam também nomes internos que apontam para a origem da conta: `rumolog-*` nos recursos, o perfil `cdk-manager-dev`, `sginfra-adm-operacoes` e o usuário `rumolog-dev-ci-deploy` (cerca de 30 ocorrências). Nada disso é credencial nem afeta eliminatório ou nota. Não vale um commit a 4h do prazo.
- Sem default em `account_id`, um `tofu plan` sem a variável agora para e pede o valor. Está documentado e não afeta o júri, que não aplica infra.
- O teto de 20 ligações por dia pode se esgotar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit.
