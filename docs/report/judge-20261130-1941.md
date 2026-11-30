# Judge: RODAR (projeto), 2026-11-30 19:41

Gatilho: push na main de rodar-backend cf667a3 por HenryFacens. Repositórios avaliados: rodar-backend cf667a3, rodar-web fddc7aa, rodar-mobile 2469934, rodar-keycloak b5bc736.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 4h17 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1912](judge-20261130-1912.md), 25/40): **a nota não muda.** O único push desde então foi `265e0cd` + merge `cf667a3` no backend: 8 arquivos de infra e documentação (+23/−21), que tiram o ID da conta AWS e o nome da empresa dos arquivos. `git diff 03f5f28 cf667a3 -- backend` está vazio. Web, mobile e keycloak estão no mesmo commit da rodada anterior.

Ponto de partida, conferido:
- `repos/rodar-backend/score.md` (19h40, sobre `cf667a3`, a HEAD): **16/20**. Aceito.
- `repos/rodar-web/score.md` (18h53, `17c8489`): até `fddc7aa`, só `README.md`. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (19h02, `acf2440`): até `2469934`, só 1 frase do README. Mantenho **14/20**.
- `rodar-keycloak`: sem score.md. HEAD `b5bc736`, igual à rodada anterior. Mantenho a estimativa de **10/20**.

**Conferido às 19h42 (-03):** o `/health` respondeu `ok`, `banco_ok`, `sip_configurado`, `demo_ligacao`, `twilio_configurado` e `llm_upstream`, todos `true`, mas com **`sha: "03f5f28"`**: o deploy de `cf667a3` ainda não assentou (ou falhou). Como o código da API é idêntico, não muda nota. A Vercel respondeu 200 em `/home` (só o código HTTP). O `evidence/` do backend não mudou: a última sessão real de voz registrada continua sendo a de 29/11. Nenhum README ganhou link de vídeo.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min continua sem existir, e faltam cerca de 4h17.** Sem ele, a submissão fica incompleta e o projeto é **desclassificado**. Nenhum README tem link de YouTube; os comentários-lembrete seguem no web (l.46), no backend (l.59) e no mobile (l.49). O OK do `check-rules` no web é **falso positivo** (pega o comentário e os `tour.mp4` de 1 min). O último push, de novo, foi higiene de infra, não o vídeo.
- **Deploy de `cf667a3` não confirmado:** `/health` ainda em `03f5f28` às 19h42. Conferir que a CI fechou verde e que `api` e `voice-agent` não entraram no ciclo de processos mortos visto em 30/11 de manhã. Cada push no backend reinicia os dois.
- **Promessa quebrada em três READMEs, sem mudança:** "demo do app com voz e vídeo de apresentação" no backend (l.8), no mobile (l.25) e no keycloak (l.24). O web, para onde os três apontam, não tem esse vídeo.
- **Frase errada no web, sem mudança:** *Links no ar* diz que a fala do visitante na ligação da demo "não é gravada **nem transcrita**". O backend transcreve: a fala fica até 10 min na memória (`lembrar_fala_demo`) e vai ao vivo pelo canal `fala_demo`. O correto é "não é gravada; a transcrição só aparece ao vivo para você e some em 10 min". Um jurado de dados/ML que leia o código vê a contradição numa frase de privacidade.
- **H1: a voz é a porta de entrada recomendada e não está provada na versão publicada.** O crédito dos dois provedores estava esgotado em 30/11 de manhã e não foi reconferido. Se faltar, o primeiro clique mostra "voz indisponível" e **H1 cai de 6 para 5**. *Precisa de humano.*
- **rodar-keycloak** segue como "protótipo pendente", com 4 RISCOS de README. Não submetam no S3.
- **X2** segue *precisa de humano* (origem AvisAI em 21–22/11, depois da abertura).
- **STATUS desatualizado** (o time corrige com `/registrar`, em `rodar-ideas`): backend em `8988bcc`, web em `17c8489`, mobile em `7cc5f45` (28/11).

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | cf667a3 (no ar ainda `03f5f28`, código igual) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (19h40, mesmo commit da HEAD) |
| rodar-web | fddc7aa | 8 | 8 | **16** | `repos/rodar-web/score.md` (18h53, `17c8489`). Até a HEAD só mudou o README: aceito |
| rodar-mobile | 2469934 | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h02, `acf2440`). Até a HEAD só mudou 1 linha do README: aceito |
| rodar-keycloak | b5bc736 | 4 | 6 | **10** | Estimativa do judge projeto. Não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. Web e API no ar, com banco e telefonia configurados (`/health` 19h42). A demo abre sem login, mostra os R$ 525 de estadia, avisa quando a voz falta e trata os erros do OCOREN: o caminho em texto, de ponta a ponta, segura o 6. A voz, diferencial e primeiro clique recomendado, não tem sessão real registrada na versão publicada desde 29/11, e o e2e 20/20 no Galaxy A15 foi contra backend local. Com tour e ligação reais em produção mostrados no vídeo, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém (o código não mudou). Backend em camadas, 515 testes, tetos no Postgres, migrações encadeadas e infra OpenTofu, agora sem ID de conta fixo. Web com 184 testes e CI com lint, typecheck, build e e2e Playwright; mobile com 140 testes e e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Contra: estado da demo em memória por processo, `MobileWebDemoPage.tsx` (~1.200 linhas), `useTrip.ts` (1.549) e falta de teste de contrato do OCOREN |
| H3 | Impacto | 8 | Mantém. Números com fonte (IER 2025/SETCESP 5h09 e 11h40, CNTA 91% sem estadia, Lei 11.442/ANTT), conta em R$ (R$ 525 por entrega, ~R$ 113 mil/mês numa frota de 50), relatos de recebedores em Sorocaba e Itu declarados "sem piloto", e o OCOREN materializando a integração com o TMS. Não chega a 9 sem medição com usuário real ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe. Os READMEs são claros e a frase do topo funciona para quem não é de logística, mas o critério é o vídeo, e três READMEs prometem um vídeo que não está lá. Com o roteiro abaixo, nota provável 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos **só se o vídeo for submetido** (X7). Com vídeo e voz provada: provável 30-31/40. Sem vídeo: desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Datas compatíveis; READMEs citam o AvisAI de 21–22/11. `hfoletto/edi-proceda` declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Públicos, não são fork. Manter até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Literais fictícios: `+5519900000002` (`.env.example`, `settings.py`, `ecs.tf`), `+5511900000001`/`carlos@rotasul.test` (`seed.py`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`); falso positivo no `rodar-logo.svg`. Ressalvas: `/auth/sso` sem senha, visitante pode digitar número de terceiro (há teto e aviso de demonstração), e a frase "nem transcrita" do web está errada |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5); faltam ~4h17 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Main em dia nos quatro. Todo push no backend faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | Jeferson, Henry, Lucas e Eduardo: conferir no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS, fluxo motorista–recebedor–CCO. Saúde/segurança fora do centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 10 RISCOS.**
- Nos quatro repos: OK em X1, X3, X4, X7/X8 (main em dia), sem `.env` nem credencial versionada.
- rodar-backend: RISCO sem link do vídeo; RISCO telefones (`.env.example`, `settings.py`, `seed.py`, `demo.py`), conferidos e fictícios.
- rodar-web: tudo OK, mas o OK do vídeo é falso positivo; RISCO telefones em `docs/RODAR-telas` e `dispatch.ts` (exemplo de formato, fictício).
- rodar-mobile: RISCO sem link do vídeo.
- rodar-keycloak: RISCO sem dependências, demo, vídeo e separação de terceiros; falso positivo de CPF/telefone no SVG.
- Prazo: faltam 4h18.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5, S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | precisa de humano. Sugestão: "O caminhão para 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | precisa de humano |
| S3 | Link de cada repositório | precisa de humano. Submetam web (principal), backend e mobile. Não o keycloak |
| S4 | Demo HTTPS no ar | **OK** (Vercel 200, API 200 às 19h42). Link principal no painel: `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | precisa de humano |

## Maior retorno

Faltam cerca de 4h17. Só entra o que evita desclassificação e o que sobe H1 e H3. **Nenhum push até o vídeo existir**: a última rodada (infra sem ID de conta) não mudou ponto nenhum e ainda deixou o deploy pendente.

1. **Gravar agora o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel.** Roteiro para um júri que nunca viu uma doca:
   - abrir com o caminhão parado ("11h40 em média num CD de SP", fonte na tela), em uma frase;
   - painel com os R$ 525 de estadia;
   - ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - 15-20 s do app no A15 com voz real;
   - fechar no OCOREN, a prova da espera que vai para o TMS.

   Se a voz falhar, gravem em **Só texto** e usem o trecho das ligações de 29/11, dizendo a data. **X7 RISCO→OK e H4 3→6 = +3.** Sem isso a nota vira zero.
2. **Provar a voz em produção durante a gravação, sem commit.** Conferir antes o crédito do LiveKit Inference e da OpenAI e que o `/health` mostra o `sha` final. Fazer um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo**. O mesmo take serve ao vídeo. **H1 6→7/8 = +1 a +2.** Se não der, o commit final recomenda **Só texto** como porta de entrada, o que **evita H1 6→5**.
3. **Um único commit de README por repo entre 23h00 e 23h30, depois parar.** Trocar os comentários (web l.46, backend l.59, mobile l.49) pelo link do vídeo; se não houver vídeo, apagar "e vídeo de apresentação" (backend l.8, mobile l.25, keycloak l.24); no web, corrigir "nem transcrita". Deixar 25 min para o deploy do backend assentar e conferir o `sha` no `/health`. **S5 OK nos READMEs e protege H1/H4 de −1 por promessa quebrada.**

## Observações

- O ID da conta AWS continua no histórico do git e restam nomes internos de recursos (`rumolog-*` etc.). Não é credencial nem eliminatório; não vale commit a 4h do prazo (e reescrever histórico é proibido pelas regras do time).
- Sem default em `account_id`, `tofu plan` agora pede a variável. Documentado; não afeta o júri.
- O teto de 20 ligações/dia pode se esgotar durante a avaliação: ajustar pela variável de ambiente na AWS, sem commit. Ponham alarme de custo.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis só pela configuração.
- O `PLAN.md` continua com *Demo path* e fases vazios. Não pesa na nota online, mas o roteiro da final precisa estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), que não existe. Não pesa na nota.
