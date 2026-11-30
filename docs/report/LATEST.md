# Judge: RODAR (projeto), 2026-11-30 19:54

Gatilho: push na main de rodar-mobile 647743f por HenryFacens. Repositórios avaliados: rodar-backend c659e1a, rodar-web 09380ad, rodar-mobile 647743f, rodar-keycloak 3b55203.

**Nota estimada: 25 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X7 sem vídeo; X2 *precisa de humano*) · Prazo: faltam cerca de 4h05 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1946](judge-20261130-1946.md), 25/40): **a nota não muda.** Desde então entraram quatro pushes, e nenhum é o vídeo:
- backend `51b0605` + merge `c659e1a`: 1 linha do README (link para o `/llms.txt`), `git diff --stat 7c49333 c659e1a` = 1 arquivo, +1/−1;
- mobile `93fe2a5` + merge `647743f`: a mesma linha no README;
- keycloak `735b6de` + merge `3b55203`: a mesma linha no README;
- web `f469a41` + merge `09380ad`: código. A versão em texto passa a explicar a fração de hora (6h40 além da franquia viram 7 h cobradas) e a linkar o `/mobile-web`, com 2 asserções novas em `tests/home.test.mjs`. São 10 linhas, só no texto escondido e no `/llms.txt`.

É a **sexta rodada seguida** de documentação ou SEO. O júri humano, que abre a página no navegador, não vê nenhuma dessas mudanças.

Ponto de partida, conferido:
- `repos/rodar-mobile/score.md` (19h53, `647743f`, a HEAD): **14/20**. Aceito.
- `repos/rodar-web/score.md` (19h44, `620ee7e`): a HEAD `09380ad` é posterior. Li o diff eu mesmo: são 10 linhas de texto e teste, sem risco para a tela. Mantenho **16/20**. A CI vai refazer o score do web.
- `repos/rodar-backend/score.md` (19h40, `cf667a3`): até `c659e1a` mudaram só 2 linhas do README. Mantenho **16/20**.
- `rodar-keycloak`: sem score.md. Até `3b55203` mudou 1 linha do README. Mantenho a estimativa de **10/20**.

**Conferido às 19h55 (-03):**
- O `/health` respondeu `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao` e `llm_upstream`, com **`sha: "7c49333"`**. O push `c659e1a` (só README) ainda vai disparar mais um deploy e reiniciar `api` e `voice-agent`.
- Na Vercel, `/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` responderam 200. Conferi só o status HTTP, não a tela nem a voz.
- O `/llms.txt` no ar continua com "robôs avaliadores" (l.3) e "os avaliadores não têm conta" (l.11). Não há link de vídeo nele.
- O `evidence/` do backend não tem sessão de voz real nova. A última continua sendo a de 29/11.

## Alertas

- **RISCO X7/S5: o vídeo de até 3 min continua sem existir, e faltam cerca de 4h05.** Sem ele, a submissão fica incompleta e o projeto é **desclassificado**. Nenhum README tem link de YouTube (`grep youtu` vazio nos quatro), e os lembretes seguem no web (l.47), no backend (l.59) e no mobile (l.49). O OK do `check-rules` no web é **falso positivo**: ele pega o comentário e os `tour.mp4` de 1 min.
- **Cada push no backend reinicia a voz.** `c659e1a` mudou 1 linha do README e vai fazer mais um deploy. Um push perto das 23h59 pode deixar o `voice-agent` caindo quando o júri abrir a demo. No backend, daqui até o fim, só o commit do link do vídeo.
- **Promessa quebrada em três READMEs:** "demo do app com voz e vídeo de apresentação" no backend (l.8), no mobile (l.25) e no keycloak (l.24). O vídeo não existe. A linha nova do `/llms.txt` foi acrescentada logo depois da promessa, sem corrigi-la.
- **Frase errada no web, ainda sem correção** (`README.md:42`): a fala do visitante "não é gravada nem transcrita". O backend transcreve: a fala fica até 10 min na memória (`lembrar_fala_demo`) e vai ao vivo pelo canal `fala_demo`. Um jurado de dados/ML vê a contradição numa frase de privacidade. Sugestão: "não é gravada; a transcrição aparece só ao vivo para você e some em 10 min".
- **"Robôs avaliadores" continua no `/llms.txt` público** e nos comentários de `staticContent.ts` e `vite.config.ts`. O push `f469a41` mexeu justamente nessa frase e manteve a expressão (o título do merge diz "versão em texto mais clara para robôs"). O conteúdo é o mesmo da página, então não é cloaking. Para um jurado humano, porém, soa como otimizar para a máquina. Troquem por "buscadores e leitores sem JavaScript".
- **H1: a voz é a porta de entrada recomendada e não está provada na versão publicada.** O crédito dos provedores estava esgotado em 30/11 de manhã e não foi reconferido. Se a voz falhar, H1 cai de 6 para 5. *Precisa de humano.*
- **rodar-keycloak** continua com os RISCOS de README e não está ligado à demo. Não o submetam no S3.
- **X2** continua *precisa de humano*: a origem é o AvisAI, de 21–22/11.
- **STATUS desatualizado** (o time corrige com `/registrar`, em `rodar-ideas`): backend em `8988bcc`, web em `17c8489` e mobile em `7cc5f45`, de 28/11.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c659e1a (no ar: `7c49333`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (19h40, `cf667a3`). Até a HEAD só mudaram 2 linhas do README: aceito |
| rodar-web | 09380ad | 8 | 8 | **16** | `repos/rodar-web/score.md` (19h44, `620ee7e`). Conferi o diff até a HEAD (10 linhas de texto e teste): aceito |
| rodar-mobile | 647743f | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h53, mesmo commit da HEAD) |
| rodar-keycloak | 3b55203 | 4 | 6 | **10** | Estimativa do judge projeto. Não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. Web e API no ar (`/health` ok em `7c49333`, com banco e telefonia configurados, e cinco rotas da Vercel com 200). A demo abre sem login, mostra os R$ 525 de estadia, avisa quando falta voz e trata os erros do OCOREN, e esse caminho em texto, de ponta a ponta, segura o 6. A voz, que é o diferencial e o primeiro clique recomendado, não tem sessão real registrada na versão publicada desde 29/11. Com tour e ligação reais em produção mostrados no vídeo, vai a 7-8 |
| H2 | Implementação técnica | 8 | Mantém. Backend em camadas, com 515 testes, tetos no Postgres, migrações e infra OpenTofu. Web com 186 testes e CI com lint, typecheck, build e e2e Playwright. Mobile com 140 testes e e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Contra: estado da demo em memória por processo, `MobileWebDemoPage.tsx` com ~1.200 linhas, `useTrip.ts` com ~1.550 e nenhum teste de contrato do OCOREN |
| H3 | Impacto | 8 | Mantém. Números com fonte (IER 2025/SETCESP, 5h09 e 11h40; CNTA, 91% sem estadia; Lei 11.442/ANTT) e conta em R$ (R$ 525 por entrega, ~R$ 113 mil/mês numa frota de 50). A versão em texto agora explica a fração de hora, mas só no `/llms.txt`. Os relatos de Sorocaba e Itu estão declarados "sem piloto". Não chega a 9 sem medição com usuário real ou piloto |
| H4 | Comunicação | 3 | *Precisa de humano.* O vídeo não existe, e o critério é o vídeo. Os READMEs são claros, e a frase "Seu caminhão ficou 11h40 na doca. Agora isso tem registro." funciona para quem não é de logística. Mas três READMEs prometem um vídeo que não está lá. Com o roteiro abaixo, nota provável 6-7 |
| | **Total** | **25/40** | Passa dos 20 por 5 pontos **só se o vídeo for submetido** (X7). Com vídeo e voz provada, provável 30-31/40. Sem vídeo, desclassificado |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | As datas são compatíveis, e os READMEs citam o AvisAI de 21–22/11. `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Públicos, sem fork. Manter até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Literais fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`), texto de exemplo em `demo.py` e falso positivo no `rodar-logo.svg`. Ressalvas: o visitante pode digitar o número de um terceiro (há teto e aviso de demonstração), e a frase "nem transcrita" do web está errada |
| X7 | Submissão completa até 30/11 23h59 | **RISCO** | Falta o vídeo (S5), e faltam ~4h05 |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Main em dia nos quatro. Todo push no backend faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | Jeferson, Henry, Lucas e Eduardo: conferir no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e fluxo motorista–recebedor–CCO. Saúde e segurança ficam fora do centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 9 RISCOS.**
- Nos quatro repos: OK em X1, X3, X4 (público) e X7/X8 (main em dia), sem `.env` nem credencial versionada.
- rodar-backend: RISCO sem link do vídeo, e RISCO de telefones (`.env.example`, `settings.py`, `seed.py`, `demo.py`), conferidos e fictícios.
- rodar-web: tudo OK no README, mas o OK do vídeo é falso positivo. RISCO de telefones em `docs/RODAR-telas` e `dispatch.ts`, exemplos de formato e fictícios.
- rodar-mobile: RISCO sem link do vídeo.
- rodar-keycloak: RISCO sem dependências, sem vídeo e sem separação de terceiros, e falso positivo de telefone no SVG.
- Prazo: faltam 4h05.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | *precisa de humano*. Sugestão: "Seu caminhão ficou 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | *precisa de humano* |
| S3 | Link de cada repositório | *precisa de humano*. Submetam web (principal), backend e mobile, sem o keycloak |
| S4 | Demo HTTPS no ar | **OK** em HTTP: Vercel 200 em cinco rotas e API ok em `7c49333` às 19h55. A tela e a voz precisam de humano. Link principal no painel: `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **FALTA** |
| S6 | Aceite do regulamento | *precisa de humano* |

## Maior retorno

Faltam cerca de 4h05. Só entra o que evita desclassificação e o que sobe H1 e H3. **Nenhum push até o vídeo existir.** As seis últimas rodadas não mudaram nenhum ponto, e cada push no backend reinicia a voz.

1. **Gravar agora o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel.** Roteiro para um júri que nunca viu uma doca:
   - abrir com o caminhão parado, em uma frase ("11h40 na doca, segundo o IER 2025", com a fonte na tela);
   - mostrar o painel com os R$ 525 de estadia e a regra da fração de hora;
   - mostrar a ligação ao recebedor, que se anuncia como demonstração e confirma a doca;
   - 15-20 s do app no A15 com voz real;
   - fechar no OCOREN, a prova de que a espera chega ao TMS.

   Se a voz falhar, gravem em **Só texto** e usem o trecho das ligações de 29/11, dizendo a data. **X7 RISCO→OK e H4 3→6 = +3.** Sem isso, a nota vira zero.
2. **Provar a voz em produção durante a gravação, sem commit.** Antes, conferir o crédito do LiveKit Inference e da OpenAI e esperar o `/health` mostrar `c659e1a`. Depois, fazer um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo**. O mesmo take serve ao vídeo. **H1 6→7/8 = +1 a +2.** Se não der, o commit final recomenda **Só texto** como porta de entrada, o que **evita H1 6→5**.
3. **Um único commit de README por repo entre 23h00 e 23h30, e depois parar.**
   - Trocar os comentários pelo link do vídeo: web l.47, backend l.59, mobile l.49.
   - Se não houver vídeo, apagar "e vídeo de apresentação": backend l.8, mobile l.25, keycloak l.24.
   - No web, corrigir "nem transcrita" (l.42) e trocar "robôs avaliadores" por "buscadores" no locale do `/llms.txt`.
   - Deixar 25 min para o deploy do backend assentar e conferir o `sha` no `/health`.

   **S5 OK nos READMEs, e protege H1/H4 de −1 por promessa quebrada.**

## Observações

- A versão em texto (`#rodar-texto` e `/llms.txt`) é limpa e boa para acessibilidade e buscadores. A nota sobre a fração de hora é correta e tem teste. Ela não muda nenhuma nota: o júri humano não a vê.
- O texto escondido agora vai "no HTML de qualquer endereço do site, inclusive do painel". Não é cloaking, porque o conteúdo é o mesmo da home, mas no painel ele não corresponde à tela. Não vale mexer a 4h do prazo.
- O ID da conta AWS continua no histórico do git. Não é credencial nem eliminatório, e reescrever histórico é proibido pelas regras do time.
- O teto de 20 ligações/dia pode se esgotar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit, e ponham alarme de custo.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis só pela configuração.
- O `PLAN.md` continua com *Demo path* e fases vazios. Não pesa na nota online, mas o roteiro da final precisa estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), que não existe. Não pesa na nota.
