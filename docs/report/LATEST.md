# Judge: RODAR (projeto), 2026-11-30 20:53

Gatilho: push na main de rodar-web 248b065 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend 0ad28e5, rodar-web 248b065, rodar-mobile ac40a2f, rodar-keycloak f65ff6c.

**Nota estimada: 27 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 *precisa de humano* (X7/S5: duração e conteúdo do vídeo; X2) · Prazo: faltam cerca de 3h05 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-2004](judge-20261130-2004.md), 27/40): **a nota não muda.** Desde então entraram:
- `0ad28e5` (backend), `ac40a2f` (mobile) e `f65ff6c` (keycloak), às 20h00, de Eduardo: cada um acrescenta **uma linha** no README, com o link do vídeo `youtu.be/1K5iVs-vpV0`, e no backend e no mobile apaga o comentário reservado. Isso fecha os RISCOS de S5 que o `check-rules.sh` marcava nesses dois repos desde a manhã. O vídeo agora está nos quatro READMEs.
- `248b065` (web): no `/llms.txt` e na versão em texto escondida, "robôs avaliadores" passou a ser "ferramentas automáticas". São 4 linhas e nada muda na tela.

Nenhum desses commits toca em código. Eles tiram risco de submissão, mas não mudam o que o produto faz.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (20h52, `248b065`, a HEAD): **16/20**. Aceito.
- `repos/rodar-backend/score.md` (19h40, `cf667a3`): até a HEAD `0ad28e5` só mudou o README (`git diff c659e1a 0ad28e5`: +1/−1). Mantenho **16/20**. Esse score é anterior à HEAD, e fui eu quem conferiu o diff.
- `repos/rodar-mobile/score.md` (19h53, `647743f`): até a HEAD `ac40a2f` só mudou o README (+1/−1, o link do vídeo). Mantenho **14/20**, e o RISCO S5 que esse score registrava deixa de valer.
- `rodar-keycloak`: não tem score.md. Só entrou a linha do vídeo. Mantenho a estimativa de **10/20**.

**Conferido às 20h54 (-03):**
- `/health` do backend: `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao`, `llm_upstream` e `auth_obrigatoria` todos `true`, com **`sha: "0ad28e5"`**. O deploy está em dia com a main. O `auth_obrigatoria: true` já aparecia no `/health` das 19h40 (score do backend), então não é mudança nova, ao contrário do que sugere o score do web. Mesmo assim, ninguém refez a voz na URL pública.
- Vercel: `/home`, `/dashboard/mobile-demo` e `/llms.txt` responderam 200. O `/llms.txt` publicado já diz "ferramentas automáticas", o que confirma que o deploy de `248b065` está no ar.
- YouTube oEmbed: 200, título "hackbrasil 2026 v3 legendado", canal de um integrante. Abre sem login. **A duração não foi lida**, porque a página não devolve `lengthSeconds` a um cliente sem navegador, e o conteúdo não foi visto.
- `rodar-web/README.md:42` **continua dizendo que a fala do visitante "não é gravada nem transcrita"**. É a quarta rodada com esse aviso.

## Alertas

- **Precisa de humano (X7/S5), e é o que pode zerar a nota:** abram `https://youtu.be/1K5iVs-vpV0` numa aba anônima e confiram três coisas: (1) **no máximo 3:00**; (2) **mostra o produto funcionando** (painel, demo, voz), e não só slides; (3) está público ou não listado. Depois ponham o link no **campo do painel**, porque o README não substitui o painel. Os quatro READMEs descrevem o vídeo como "explicação do projeto RODAR", o que soa como apresentação e não como demo. Se for só explicação, H4 cai para 3-4.
- **Precisa de humano (H1): a voz é o primeiro clique recomendado e não foi provada no `sha` publicado.** O crédito dos provedores estava esgotado na manhã de 30/11, e não há registro de recarga. Se o jurado clicar em **Começar com voz** e receber `voz_indisponivel`, H1 cai de 6 para 5.
- **Frase de privacidade errada no web (`README.md:42`):** "nem transcrita". O backend transcreve a fala ao vivo (canal `fala_demo`, até 10 min em memória). Um jurado de dados/ML percebe isso. Corrigir só vale a pena se já houver um push do web por outro motivo.
- **Cada push no backend faz deploy e reinicia a voz.** O `sha` no ar é `0ad28e5`, estável. **Não mexam mais no backend.** Se mexerem, que seja até 23h00, conferindo o `sha` no `/health`.
- **Vários pushes só de texto nesta reta final**, na forma de oito commits de README e da versão escondida desde as 19h. Nenhum deles mexeu na nota. Daqui em diante, cada push é risco sem retorno.
- **rodar-keycloak:** o `check-rules.sh` aponta RISCO por não ter dependências nem separação de terceiros no README. Também não está ligado à demo. **Não o submetam no S3.**
- **X2** segue *precisa de humano* (origem no AvisAI, de 21 e 22/11).
- **STATUS desatualizado** (o time corrige com `/registrar`, em `rodar-ideas`): o do web está em `09380ad` e ainda diz "Falta: o link do vídeo"; o do backend, em `8988bcc`; o do mobile, em `7cc5f45`, de 28/11.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | 0ad28e5 (no ar: `0ad28e5`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (19h40, `cf667a3`). Até a HEAD só mudou o README: aceito |
| rodar-web | 248b065 | 8 | 8 | **16** | `repos/rodar-web/score.md` (20h52, a HEAD) |
| rodar-mobile | ac40a2f | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h53, `647743f`). A HEAD só acrescenta o link do vídeo: aceito, e o RISCO S5 fecha |
| rodar-keycloak | f65ff6c | 4 | 6 | **10** | Estimativa do judge projeto. Não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. A web e a API estão no ar (`/health` ok em `0ad28e5`, Vercel 200 e deploy em dia com `248b065`). A demo abre sem login, mostra os R$ 525 de estadia, avisa quando falta voz e trata os erros do OCOREN. Esse caminho em texto, ponta a ponta, sustenta o 6. A voz é o diferencial e o primeiro clique recomendado, mas não tem nenhuma sessão real registrada na versão publicada. Se o vídeo mostrar tour e ligação reais, e a voz responder na URL pública, vai a 7 |
| H2 | Implementação técnica | 8 | Mantém. O backend é em camadas, com 515 testes, tetos no Postgres, migrações Alembic e infra OpenTofu. A web tem 186 testes e CI com lint, typecheck, build e e2e Playwright. O mobile tem 140 testes e e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Contra: estado da demo em memória por processo, `MobileWebDemoPage.tsx` com ~1.200 linhas e nenhum teste de contrato do OCOREN |
| H3 | Impacto | 8 | Mantém. Os números têm fonte: IER 2025/SETCESP (5h09 e 11h40), CNTA (91% sem estadia) e Lei 11.442/ANTT. A conta chega em R$: R$ 525 por entrega, cerca de R$ 113 mil por mês numa frota de 50. Os relatos de Sorocaba e Itu estão declarados como "sem piloto". Não chega a 9 sem medição com usuário real ou piloto |
| H4 | Comunicação | 5 | *Precisa de humano.* O vídeo existe, abre sem login, é legendado e agora está nos quatro READMEs. Não vi o conteúdo nem a duração. Se tiver ≤ 3:00, abrir com o caminhão parado na doca e mostrar painel, voz e R$ 525, a nota provável é 6-7. Se estourar 3:00 ou for só explicação sem produto, 3-4 |
| | **Total** | **27/40** | Passa dos 20 por 7 pontos, **desde que o vídeo esteja no painel e tenha ≤ 3 min** (X7). Com vídeo bom e voz provada, o provável é 29-30/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web, mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | As datas batem. Os READMEs citam o AvisAI de 21–22/11, e `hfoletto/edi-proceda` está declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Públicos e sem fork. Precisam continuar assim até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Os literais são fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` com `carlos@rotasul.test` (`seed.py`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`), o exemplo em `demo.py` e um falso positivo no `rodar-logo.svg`. Ressalvas: o visitante pode digitar o número de um terceiro (há teto e aviso), e a frase "nem transcrita" está errada. Confiram que o vídeo não mostra telefone nem nome real |
| X7 | Submissão completa até 30/11 23h59 | **precisa de humano** | O vídeo existe, abre sem login e está nos quatro READMEs. Faltam conferir a duração e o conteúdo e preencher o painel (S1-S6) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | A main está em dia nos quatro. Todo push no backend faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | Jeferson, Henry, Lucas e Eduardo: conferir no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e o fluxo motorista–recebedor–CCO. Saúde e segurança ficam fora do centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 6 RISCOS** (eram 9).
- rodar-backend: tudo OK, inclusive o vídeo (fechou). Há um RISCO X6 de telefones (`.env.example`, `settings.py`, `seed.py`, `demo.py`), já conferidos: são fictícios.
- rodar-web: tudo OK. Há um RISCO X6 por `+5511999999999`, que é placeholder de validação.
- rodar-mobile: **tudo OK** (o RISCO do vídeo fechou).
- rodar-keycloak: RISCOS por não ter seção de dependências nem separação de terceiros, mais o falso positivo X6 no SVG.
- Prazo: RISCO, faltam 3h06.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | *precisa de humano*. Sugestão: "Seu caminhão ficou 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | *precisa de humano* |
| S3 | Link de cada repositório | *precisa de humano*. Submetam web (principal), backend e mobile, sem o keycloak |
| S4 | Demo HTTPS no ar | **OK** em HTTP: Vercel 200 e API ok em `0ad28e5` às 20h54. Tela e voz *precisam de humano*. Link principal: `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **precisa de humano**. O link está nos quatro READMEs e abre sem login, mas duração e conteúdo não foram conferidos. Precisa estar no painel |
| S6 | Aceite do regulamento | *precisa de humano* |

## Maior retorno

Faltam cerca de 3h05. Daqui em diante só vale o que evita desclassificação e o que sobe H1 e H3.

1. **Fechar o painel agora (S1-S6).** Conferir o vídeo em aba anônima: ≤ 3:00, produto funcionando, nenhum dado pessoal real na tela. Pôr o link no campo do painel e preencher S1, S2, S3 (web, backend e mobile), S4 (`/home`) e S6. Se o vídeo estourar 3:00 ou não mostrar o produto, recortem e troquem o link no YouTube. Trocar o vídeo mantendo o mesmo link evita commit. **X7 vai de *precisa de humano* a OK, o que evita a nota zero. Se for preciso recortar com o produto na tela, H4 5→6/7 = +1 a +2.**
2. **Provar a voz em produção, sem commit.** Conferir o crédito do LiveKit Inference e da OpenAI. Fazer, na URL pública e em aba anônima, um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste do modo LIVE. Se funcionar, **H1 6→7 = +1**. Se falhar e não der para recarregar, façam **um** push no web até 23h00, trocando a recomendação de `README.md:42` (e a do locale) para **Só texto**. Aproveitem o mesmo push para corrigir "nem transcrita". Isso **evita H1 6→5 (−1)**.
3. **Depois disso, parar de commitar.** Os oito últimos pushes só de texto não mexeram na nota, e cada push no backend reinicia a voz. O melhor uso das 3h restantes é ensaiar o tour que o jurado vai fazer e trocar o título do vídeo no YouTube para algo que fale da doca (por exemplo, "RODAR: o caminhão parado na doca vira R$"). Isso não é commit e protege H4 de −1 de percepção.

## Observações

- O vídeo está no canal pessoal de um integrante. Mantenham-no público ou não listado até o fim da avaliação e até a final.
- O teto de 20 ligações por dia pode acabar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit, e ponham alarme de custo.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis se mexem só pela configuração.
- O ID da conta AWS continua no histórico do git. Não é credencial nem eliminatório, e as regras do time proíbem reescrever histórico.
- O `PLAN.md` continua com *Demo path* e fases vazios. Isso não pesa na nota online, mas o roteiro da final tem de estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), que não existe. Não pesa na nota.
