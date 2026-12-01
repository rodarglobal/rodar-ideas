# Judge: RODAR (projeto), 2026-11-30 23:12

Gatilho: push na main de rodar-web 559ca8a por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend d931156, rodar-web 559ca8a, rodar-mobile cfc85a8, rodar-keycloak b9b5639.

**Nota estimada: 27 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 3 *precisa de humano* (X7/S5: vídeo novo no painel, duração e conteúdo; X2; X9) · Prazo: faltam cerca de 47 min para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-2053](judge-20261130-2053.md), 27/40): **a nota não muda.** Às 23h09 entrou um commit por repo (`d931156`, `559ca8a`, `cfc85a8`, `b9b5639`), todos com a mesma mensagem e **uma linha** no README: o vídeo passa de `youtu.be/1K5iVs-vpV0` para `youtu.be/88lBMsY6Y_I`. Nenhum código mudou. O commit do backend traz `[skip ci]`, então não houve deploy. O `/health` continua em `0ad28e5`, com o mesmo código da HEAD.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (23h11, `559ca8a`, a HEAD): **16/20**. Aceito.
- `repos/rodar-backend/score.md` (19h40, `cf667a3`): é anterior à HEAD. Conferi o diff `cf667a3..d931156`: só `README.md`, +3/−3. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (19h53, `647743f`): é anterior à HEAD. Conferi o diff `647743f..cfc85a8`: só `README.md`, +1/−1, que é o link do vídeo. Mantenho **14/20**, e o RISCO S5 desse score já não vale.
- `rodar-keycloak` (`f65ff6c..b9b5639`): só a linha do vídeo no README. Mantenho a estimativa de **10/20**.

**Conferido às 23h13 (-03):**
- `/health` do backend: `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao`, `llm_upstream` e `auth_obrigatoria` todos `true`, com `sha: "0ad28e5"`.
- Vercel: `/home`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` responderam 200.
- YouTube oEmbed: o vídeo novo `88lBMsY6Y_I` responde 200, ou seja, não é privado. O título é o mesmo do antigo ("hackbrasil 2026 v3 legendado"), mas está em outro canal. O antigo, `1K5iVs-vpV0`, **também continua público**. A duração não foi lida (bloqueio anti-robô ao IP da CI) e o conteúdo não foi visto.
- Os quatro READMEs apontam para `88lBMsY6Y_I`. O `/llms.txt` não cita vídeo nenhum.
- `rodar-web/README.md:42` continua dizendo que a fala do visitante "não é gravada nem transcrita". É a quinta rodada com esse aviso, e agora já não vale um push para corrigir.

## Alertas

- **Precisa de humano (X7/S5), e é o único item que pode zerar a nota nos próximos 47 min:** o campo de vídeo do painel do Hack Brasil tem de ter o **mesmo** link dos READMEs (`youtu.be/88lBMsY6Y_I`). Os dois uploads têm o mesmo título em canais diferentes, e é fácil colar o errado. Abram o link do painel em aba anônima e confiram: (1) **no máximo 3:00**; (2) mostra o produto funcionando, não só explicação; (3) abre sem login.
- **Nenhum push a partir de agora.** Qualquer commit depois de 23h59 é X8 e desclassifica. Antes disso, um push só se justifica se o vídeo do painel for diferente do dos READMEs **e** não der para trocar o do painel. Trocar o do painel resolve sem commit.
- **Precisa de humano (H1): a voz é o primeiro clique recomendado e nunca foi provada no `sha` publicado.** O crédito dos provedores estava esgotado em 30/11 de manhã, e não há registro de recarga. Se o jurado receber `voz_indisponivel`, H1 cai de 6 para 5. Corrige-se no provedor, sem commit.
- **Frase errada no web (`README.md:42`):** "nem transcrita", mas o backend transcreve a fala ao vivo (canal `fala_demo`). Não deu tempo de corrigir. Na final, digam isso antes que um jurado de dados pergunte.
- **rodar-keycloak:** RISCO por não ter dependências nem separação de terceiros no README, e não está ligado à demo. **Não o ponham no S3.**
- **X2** continua *precisa de humano* (origem no AvisAI, de 21 e 22/11).
- **STATUS desatualizado** (o time corrige com `/registrar` em `rodar-ideas`, o que pode ser feito depois do prazo): o do web está em `09380ad` e diz "vídeo ainda não gravado/linkado"; o do backend, em `8988bcc`; o do mobile, em `7cc5f45`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | d931156 (no ar: `0ad28e5`, mesmo código) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`). Até a HEAD só mudou o README: aceito |
| rodar-web | 559ca8a | 8 | 8 | **16** | `repos/rodar-web/score.md` (23h11, a HEAD) |
| rodar-mobile | cfc85a8 | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`). Até a HEAD só mudou o link do vídeo: aceito, e o RISCO S5 fecha |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar (`/health` ok em `0ad28e5`, quatro rotas da Vercel com 200). A demo abre sem login, mostra os R$ 525 de estadia, avisa quando falta voz e trata os erros do OCOREN. Esse caminho em texto, ponta a ponta, sustenta o 6. A voz é o diferencial e o primeiro clique recomendado, mas não tem nenhuma sessão real registrada na versão publicada. Se o vídeo mostrar tour e ligação reais e a voz responder na URL pública, vai a 7 |
| H2 | Implementação técnica | 8 | Mantém. O backend é em camadas, com 515 testes, tetos no Postgres, migrações Alembic e infra OpenTofu. A web tem 186 testes e CI com lint, typecheck, build e e2e Playwright. O mobile tem 140 testes e e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Contra: estado da demo em memória por processo, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas e nenhum teste de contrato do OCOREN |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. A conta chega em R$: R$ 525 por entrega, cerca de R$ 113 mil por mês numa frota de 50. Os relatos de Sorocaba e Itu estão declarados como "sem piloto". Não chega a 9 sem medição com usuário real ou piloto |
| H4 | Comunicação | 5 | *Precisa de humano.* Há um vídeo novo, legendado, público ou não listado, nos quatro READMEs. Não vi o conteúdo nem a duração. Os READMEs o chamam de "explicação do projeto", o que sugere apresentação e não demo. Se tiver no máximo 3:00, abrir com o caminhão parado na doca e mostrar painel, voz e R$ 525, a nota provável é 6-7. Se estourar 3:00 ou não mostrar o produto, 3-4 |
| | **Total** | **27/40** | Passa dos 20 por 7 pontos, **desde que o painel tenha o vídeo certo, com no máximo 3 min** (X7). Com vídeo bom e voz provada, o provável é 29-30/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | As datas batem. Os READMEs citam o AvisAI de 21–22/11, e `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Públicos e sem fork. Precisam continuar assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`), o exemplo em `demo.py:144` e um falso positivo no `rodar-logo.svg`. Ressalvas: o visitante pode digitar o número de um terceiro (há teto e aviso), e a frase "nem transcrita" está errada. Confiram que o vídeo novo não mostra telefone nem nome real |
| X7 | Submissão completa até 30/11 23h59 | **precisa de humano** | O link novo está nos quatro READMEs e não é privado. Faltam: o mesmo link no painel, a duração e o conteúdo conferidos, e S1-S6 preenchidos |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Último commit nos quatro: 30/11 23h09. Main em dia com o remote |
| X9 | Time de 1 a 4, todos na final | precisa de humano | Jeferson, Henry, Lucas e Eduardo: conferir no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo motorista–recebedor–CCO. Saúde e segurança ficam fora do centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 6 RISCOS** (iguais aos de 20h53).
- rodar-backend: tudo OK. RISCO X6 de telefones (`.env.example:43`, `settings.py:46`, `seed.py:36,105`, `demo.py:144`), já conferidos: são fictícios.
- rodar-web: tudo OK. RISCO X6 por `+5511999999999` em mensagens de validação e no blob de `docs/RODAR-telas`. São placeholders.
- rodar-mobile: tudo OK, sem riscos.
- rodar-keycloak: X1, licença, demo, vídeo e simulado OK. RISCOS por não ter seção de dependências nem separação de terceiros, mais o falso positivo X6 no SVG.
- Todos: nenhum `.env` nem credencial versionados, main em dia, públicos e sem fork.
- Prazo: RISCO, faltam 0h47m.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | *precisa de humano*. Sugestão: "Seu caminhão ficou 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | *precisa de humano* |
| S3 | Link de cada repositório | *precisa de humano*. Submetam web (principal), backend e mobile, sem o keycloak |
| S4 | Demo HTTPS no ar | **OK** em HTTP: quatro rotas da Vercel com 200 e API ok em `0ad28e5` às 23h13. Tela e voz *precisam de humano*. Link principal: `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **precisa de humano**. `youtu.be/88lBMsY6Y_I` está nos quatro READMEs e não é privado. Faltam a duração, o conteúdo e o **mesmo** link no painel |
| S6 | Aceite do regulamento | *precisa de humano* |

## Maior retorno

Faltam cerca de 47 min. Só vale o que evita desclassificação e o que protege H1.

1. **Agora: fechar o painel com o vídeo certo.** Colem `youtu.be/88lBMsY6Y_I` no campo do vídeo, abram esse link em aba anônima e confiram que dura no máximo 3:00 e mostra o produto. Preencham S1, S2, S3 (web, backend e mobile), S4 (`/home`) e S6 e **enviem antes das 23h50**, com folga. Se o vídeo estourar 3:00, não há tempo para recortar com segurança: ponham no painel o que estiver dentro do limite, seja o antigo ou o novo, mesmo que o README aponte outro. **X7 vai de *precisa de humano* a OK, o que evita a nota zero (−27 evitado).**
2. **Sem commit, provar a voz na URL pública.** Abram `/dashboard/mobile-demo` em aba anônima, cliquem em **Começar com voz** e façam uma ligação para o celular de alguém do time. Se der `voz_indisponivel`, recarreguem o crédito do LiveKit Inference ou da OpenAI, porque isso não é commit e vale durante toda a avaliação. **Evita H1 6→5 (−1). Se funcionar e o vídeo mostrar, H1 6→7 = +1.**
3. **Depois das 23h59: nenhum commit até 12/12 (X8).** Troquem o título do vídeo no YouTube para um que fale da doca (por exemplo, "RODAR: o caminhão parado na doca vira R$") e tirem o antigo de circulação, deixando-o privado **só se** o painel não apontar para ele. Mantenham Vercel, AWS e crédito de voz no ar. **Protege H4 5→6 em percepção (+1 provável) e o H1 durante a avaliação.**

## Observações

- O commit do backend usou `[skip ci]`, o que evitou um deploy e um reinício da voz a 50 min do prazo. Foi a escolha certa.
- O `/llms.txt` não traz o link do vídeo. Não pesa na nota e não há mais como corrigir.
- O teto de 20 ligações por dia pode acabar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit, e ponham alarme de custo.
- O ID da conta AWS continua no histórico do git. Não é credencial nem eliminatório, e as regras do time proíbem reescrever histórico.
- O `PLAN.md` continua com *Demo path* e fases vazios. Isso não pesa na nota online, mas o roteiro da final tem de estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), que não existe. Não pesa na nota.
- `/registrar` e `/judge` escrevem só em `rodar-ideas`, que não é submetido, e podem continuar depois do prazo.
