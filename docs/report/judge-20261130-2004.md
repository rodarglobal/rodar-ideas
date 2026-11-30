# Judge: RODAR (projeto), 2026-11-30 20:04

Gatilho: push na main de rodar-web b06a1a6 por L0G1C06.
Repositórios avaliados (clonados em ../): rodar-backend c659e1a, rodar-web b06a1a6, rodar-mobile 647743f, rodar-keycloak 3b55203.

**Nota estimada: 27 / 40** (final exige 20) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 *precisa de humano* (X7/S5: duração e conteúdo do vídeo; X2) · Prazo: faltam cerca de 3h55 para 30/11 23h59

**Comparação com o relatório anterior** ([judge-20261130-1954](judge-20261130-1954.md), 25/40): **+2, e é a primeira rodada em sete que muda a nota.** O motivo é `b06a1a6`: **o vídeo existe.** O README do rodar-web agora tem `https://youtu.be/1K5iVs-vpV0` na tabela *Comece por aqui*. Com isso, o maior risco da submissão (X7 sem vídeo, que desclassifica) deixa de ser RISCO e vira *precisa de humano*: falta confirmar a duração e se o vídeo mostra o produto funcionando.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (20h02, `b06a1a6`, a HEAD): **16/20**. Aceito.
- `repos/rodar-mobile/score.md` (19h53, `647743f`, a HEAD): **14/20**. Aceito.
- `repos/rodar-backend/score.md` (19h40, `cf667a3`): até a HEAD `c659e1a` mudaram só 2 linhas do README. Mantenho **16/20**.
- `rodar-keycloak`: sem score.md e sem mudança de código. Mantenho a estimativa de **10/20**.

**Conferido às 20h04 (-03):**
- `/health`: `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao`, `llm_upstream` todos true, **`sha: "c659e1a"`**. O deploy do backend está em dia com a main. Isso prova configuração, não saldo de crédito de voz.
- Vercel: `/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` com 200. Só status HTTP, não a tela nem a voz.
- YouTube oEmbed: 200, título "hackbrasil 2026 v3 legendado". O vídeo abre sem login (público ou não listado). **A duração não foi lida** (a página não devolve `lengthSeconds` a um cliente sem navegador) e o conteúdo não foi visto.
- `/llms.txt` no ar: a linha 3 continua com "robôs avaliadores" e não tem o link do vídeo.
- `grep youtu`: o link está só no README do web. Backend (l.59) e mobile (l.49) seguem com o comentário reservado.

## Alertas

- **Precisa de humano (X7/S5), o item mais importante das próximas 4h:** abram `https://youtu.be/1K5iVs-vpV0` numa aba anônima e confiram (1) que tem **no máximo 3:00**, (2) que **mostra o produto funcionando** (painel, demo, voz), e não só slides, e (3) que está público ou não listado, não privado. Se passar de 3:00 ou for só explicação, re-cortem e substituam o link antes das 23h59. A descrição no README ("Explicação do projeto RODAR") não ajuda: diz pouco e pode ler como apresentação em vez de demo.
- **Ponham o link do vídeo no painel (S5).** O README não substitui o campo do painel. Sem o campo preenchido, a submissão fica incompleta (X7).
- **Cada push no backend faz deploy e reinicia a voz.** O `/health` está em `c659e1a` agora, estável. Se forem pôr o link do vídeo no README do backend, façam isso **até 23h00** e confiram o `sha` no `/health` em seguida. Se não der tempo, não mexam no backend: a linha 8 já manda o júri ao rodar-web, onde o vídeo está.
- **O vídeo só aparece em *Comece por aqui*.** A tabela *Para o júri* (*Ver sem instalar nada*) aponta só para os tours de 1 min. Um jurado que pule direto para lá pode achar que o `tour.mp4` é o vídeo da submissão. Uma linha resolve: "Vídeo da submissão (≤ 3 min)".
- **Frase errada no web, sem correção** (`README.md:42`): a fala do visitante "não é gravada nem transcrita". O backend transcreve ao vivo (canal `fala_demo`, até 10 min em memória). Um jurado de dados/ML nota a contradição numa frase de privacidade. Sugestão: "não é gravada; a transcrição aparece só ao vivo para você e some em 10 min".
- **"Robôs avaliadores" continua no `/llms.txt` público** (l.3). Troquem por "buscadores e leitores sem JavaScript" no mesmo commit, se houver.
- **H1: a voz é a porta de entrada recomendada e não está provada na versão publicada.** O crédito dos provedores estava esgotado na manhã de 30/11 e não há registro de recarga. Se falhar na mão do júri, H1 cai de 6 para 5. *Precisa de humano.* Se o vídeo mostrar a voz funcionando, isso compensa parte do risco.
- **rodar-keycloak:** RISCOS de README (sem dependências, sem vídeo, sem separação de terceiros) e não ligado à demo. Não o submetam no S3.
- **X2** segue *precisa de humano* (origem no AvisAI de 21–22/11).
- **STATUS desatualizado** (o time corrige com `/registrar`, em `rodar-ideas`): web ainda diz "Falta: o link do vídeo" (`09380ad`); backend em `8988bcc`; mobile em `7cc5f45`, de 28/11.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c659e1a (no ar: `c659e1a`) | 7 | 9 | **16** | `repos/rodar-backend/score.md` (19h40, `cf667a3`). Até a HEAD só mudaram 2 linhas do README: aceito |
| rodar-web | b06a1a6 | 8 | 8 | **16** | `repos/rodar-web/score.md` (20h02, a HEAD) |
| rodar-mobile | 647743f | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (19h53, a HEAD) |
| rodar-keycloak | 3b55203 | 4 | 6 | **10** | Estimativa do judge projeto. Não está ligado à demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém. Web e API no ar (`/health` ok em `c659e1a`, cinco rotas da Vercel com 200). A demo abre sem login, mostra os R$ 525 de estadia, avisa quando falta voz e trata os erros do OCOREN: esse caminho em texto, ponta a ponta, segura o 6. A voz, que é o diferencial e o primeiro clique recomendado, não tem sessão real registrada na versão publicada desde 29/11. Se o vídeo mostrar tour e ligação reais, e a voz responder na URL pública, vai a 7 |
| H2 | Implementação técnica | 8 | Mantém. Backend em camadas, 515 testes, tetos no Postgres, migrações e infra OpenTofu. Web com 186 testes e CI com lint, typecheck, build e e2e Playwright. Mobile com 140 testes e e2e em aparelho. LiveKit, SIP, SSE, Google Routes e EDI OCOREN são integrações não triviais. Contra: estado da demo em memória por processo, `MobileWebDemoPage.tsx` com ~1.200 linhas, `useTrip.ts` com ~1.550, sem teste de contrato do OCOREN |
| H3 | Impacto | 8 | Mantém. Números com fonte (IER 2025/SETCESP, 5h09 e 11h40; CNTA, 91% sem estadia; Lei 11.442/ANTT) e conta em R$ (R$ 525 por entrega, ~R$ 113 mil/mês numa frota de 50). Relatos de Sorocaba e Itu declarados "sem piloto". Não chega a 9 sem medição com usuário real ou piloto |
| H4 | Comunicação | 5 | *Precisa de humano.* Sobe de 3 porque o vídeo existe, abre sem login e é legendado ("v3", sinal de que foi revisado). Não vi o conteúdo nem a duração, e nota acima de 5 exige ver o produto ao vivo e o problema em 1 frase. Se tiver ≤ 3:00, abrir com o caminhão parado na doca e mostrar painel + voz + R$ 525, nota provável 6-7. Se estourar 3:00 ou for só explicação sem produto, 3-4 |
| | **Total** | **27/40** | Passa dos 20 por 7 pontos, **desde que o vídeo esteja no painel e tenha ≤ 3 min** (X7). Com vídeo bom e voz provada, provável 29-30/40 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repos públicos, criados depois de 04/11 21h, sem fork | OK | Primeiros commits em 22/11 (backend, web e mobile) e 26/11 (keycloak) |
| X2 | Sem código privado anterior | **precisa de humano** | Datas compatíveis; os READMEs citam o AvisAI de 21–22/11. `hfoletto/edi-proceda` declarado como referência |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK | Públicos, sem fork. Manter até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real | OK com ressalva | Literais fictícios: `+5519900000002` (`.env.example`, `settings.py`), `+5511900000001` (`seed.py`), `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`), exemplo em `demo.py` e falso positivo no `rodar-logo.svg`. Ressalvas: o visitante pode digitar o número de um terceiro (há teto e aviso de demonstração); a frase "nem transcrita" do web está errada. O vídeo não foi visto: confiram que não aparece telefone ou nome real na tela |
| X7 | Submissão completa até 30/11 23h59 | **precisa de humano** | Era RISCO. O vídeo existe e abre sem login. Falta conferir a duração (≤ 3:00), o conteúdo e o preenchimento do painel (S1-S6) |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora | Main em dia nos quatro. Todo push no backend faz deploy |
| X9 | Time de 1 a 4, todos na final | precisa de humano | Jeferson, Henry, Lucas e Eduardo: conferir no painel |
| X10 | Enquadramento | OK | Caminhão parado na doca, estadia, OCOREN para o TMS e fluxo motorista–recebedor–CCO. Saúde e segurança fora do centro |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 9 RISCOS.**
- Nos quatro repos: OK em X1, X3, X4 (público) e X7/X8 (main em dia), sem `.env` nem credencial versionada.
- rodar-backend: RISCO sem link do vídeo; RISCO de telefones (`.env.example`, `settings.py`, `seed.py`, `demo.py`), conferidos e fictícios.
- rodar-web: README todo OK, e o OK do vídeo agora é **real** (`youtu.be/1K5iVs-vpV0`). RISCO de telefones em `docs/RODAR-telas` e `dispatch.ts`, exemplos de formato.
- rodar-mobile: RISCO sem link do vídeo.
- rodar-keycloak: RISCO sem dependências, sem vídeo e sem separação de terceiros; falso positivo de telefone no SVG.
- Prazo: faltam 3h55.
- Checagem humana pendente: X2, X9, X10, S1, S3, S4, S5 e S6.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição no painel | *precisa de humano*. Sugestão: "Seu caminhão ficou 11h40 na doca. O RODAR avisa quem recebe, conta a estadia e transforma a espera em R$." |
| S2 | Trilha Logística & automação | *precisa de humano* |
| S3 | Link de cada repositório | *precisa de humano*. Submetam web (principal), backend e mobile, sem o keycloak |
| S4 | Demo HTTPS no ar | **OK** em HTTP: Vercel 200 em cinco rotas, API ok em `c659e1a` às 20h04. A tela e a voz precisam de humano. Link principal: `rodar-web-beta.vercel.app/home` |
| S5 | Vídeo de até 3 min, sem login | **precisa de humano**. Link existe e abre sem login (oEmbed 200). Duração e conteúdo não conferidos. Precisa estar no painel |
| S6 | Aceite do regulamento | *precisa de humano* |

## Maior retorno

Faltam cerca de 3h55. Só entra o que evita desclassificação e o que sobe H1 e H3.

1. **Fechar o S5 no painel, agora.** Conferir o vídeo em aba anônima: ≤ 3:00, mostra o produto funcionando, sem dado pessoal real na tela. Pôr o link no campo do painel e preencher S1, S2, S3 (web, backend, mobile), S4 (`/home`) e S6. Se o vídeo estourar 3:00 ou não mostrar o produto, re-cortar e trocar o link (o README do web aceita um commit de 1 linha). **X7 *precisa de humano*→OK; evita a nota zero. Se for preciso re-cortar com o produto na tela, H4 5→6/7 = +1 a +2.**
2. **Provar a voz em produção, sem commit.** Conferir o crédito do LiveKit Inference e da OpenAI. Fazer um tour com **Começar com voz**, uma ligação para o celular de alguém do time e o teste de **Conectar ao modo ao vivo** na URL pública. **H1 6→7 = +1** se funcionar. Se não funcionar, o commit final do web deve recomendar **Só texto** como porta de entrada, o que **evita H1 6→5**.
3. **Um único commit de README, no web e no mobile, até 23h00; no backend, só se sobrar tempo antes das 23h00.**
   - Web: acrescentar o vídeo na tabela *Para o júri* ("Vídeo da submissão, ≤ 3 min"); corrigir "nem transcrita" (l.42); trocar "robôs avaliadores" no locale do `/llms.txt` e incluir nele o link do vídeo.
   - Mobile (l.49) e backend (l.59): trocar o comentário pelo link. No backend isso dispara deploy: conferir o `sha` no `/health` em seguida e não mexer mais.
   - Depois, parar.

   **Fecha os RISCOS S5 do check-rules e protege H1/H4 de −1 (frase de privacidade errada, jurado que não acha o vídeo).**

## Observações

- O título do vídeo no YouTube é "hackbrasil 2026 v3 legendado". Vale um título que fale do problema (ex.: "RODAR: o caminhão parado na doca vira R$"). Isso não muda a nota, mas é o que o jurado vê antes do play. Mudar o título no YouTube não é commit.
- O vídeo é de um canal pessoal de um integrante. Não é problema de regra, mas mantenham-no público ou não listado até o fim da avaliação e até a final.
- O ID da conta AWS continua no histórico do git. Não é credencial nem eliminatório, e reescrever histórico é proibido pelas regras do time.
- O teto de 20 ligações/dia pode se esgotar durante a avaliação. Ajustem pela variável de ambiente na AWS, sem commit, e ponham alarme de custo.
- De 01/12 a 12/12, nenhum commit nos repositórios de código (X8). Crédito de voz, tetos e variáveis só pela configuração.
- O `PLAN.md` continua com *Demo path* e fases vazios. Não pesa na nota online, mas o roteiro da final precisa estar escrito antes de 12/12.
- O README do mobile promete a tag `v0.1.0-entrega` (l.477), que não existe. Não pesa na nota.
