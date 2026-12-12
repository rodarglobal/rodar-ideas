# Judge: RODAR (projeto, final presencial), 2026-12-12 12:25

Gatilho: push na main de rodar-web 5713b0f por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend c970cbd, rodar-web 5713b0f, rodar-mobile 10e2dfa, rodar-keycloak b9b5639.

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 1 RISCO (X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · Regressões: nenhuma (a do contato foi resolvida)

**Comparação com o relatório anterior** ([judge-20261212-1159](judge-20261212-1159.md), 27/40): a nota sobe 1 ponto, em H1. Entrou só o `5713b0f` (web, 12:23, dentro da janela da final), com 5 arquivos (+6/−6):
- **Resolvido:** o contato volta de `contatorodar.global@rodar.com` (domínio sem MX e à venda) para o gmail do time, que recebe mensagens. A troca está em `HomeContact.tsx:7`, `staticContent.ts:15`, `home.ts:275,613`, `index.html:26` (JSON-LD `contactPoint`) e `tests-e2e/smoke.spec.ts:81`. A mensagem do commit explica o porquê.
- **Resolvido, aderência (V2):** o monorepo `rodarglobal/rodar` agora está em `9f6d557` (`git ls-remote`, 12:25), um merge por subtree do `5713b0f`. Conferi pelo `raw.githubusercontent` de `9f6d557`: `rodar-web/src/features/home/staticContent.ts` e `rodar-web/index.html` têm o gmail, e `rodar-web/public/sitemap.xml` tem só `/home` e `/llms.txt`. O site no ar e o código enviado batem de novo.
- **Continua:** `rodar-web/README.md:42` diz que a fala na ligação da demo "não é gravada nem transcrita". O backend transcreve no canal `fala_demo`. Não mudou neste commit.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (12:23, `5713b0f`): **16/20** (H1 8, H2 8). Foi refeito agora sobre o HEAD. Aceito, e confirmei o gmail no ar.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`): é anterior ao HEAD `c970cbd`, mas de lá para cá só mudaram o README, o `.idea` e o `.gitignore` (conferido às 11h40 e às 11h59). Mantenho **16/20**. O `/health` mostra `sha: 0ad28e5`, e `git diff 0ad28e5 c970cbd -- backend` está vazio: o código no ar é o do HEAD.
- `repos/rodar-mobile/score.md` (30/11, `647743f`): é anterior ao HEAD `10e2dfa`, mas só mudaram o link do vídeo, o `.idea`, um `.pyc` e o `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não mudou. Mantenho a estimativa de **10/20**.

**Conferido às 12h25 (−03):**
- `/home`: 200, TTFB 182 ms, 21.282 B, o gmail aparece 3 vezes e `rodar.com` nenhuma.
- `/health` do backend: `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao` e `auth_obrigatoria` todos `true`.
- A voz não foi testada. O `/health` não mede o crédito do provedor.

## Alertas

- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes. O `HACKATHON.md` registra "4 credenciados e 3 pessoas presentes": se um faltar, precisa de justificativa aceita pela organização.
- **RISCO, X1 (histórico importado):** o monorepo veio por `git subtree`, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Precisa de humano, H1:** a voz não tem sessão real registrada desde 30/11. É o diferencial do pitch. Testem em aba anônima antes do palco.
- **Ainda vale:** `rodar-web/README.md:42` ("não é gravada nem transcrita") contradiz o canal `fala_demo` do backend. É texto, não quebra a demo, e o V2 pode ler como divergência entre o README e o código.
- **Depois do último envio, nenhum push.** Cada push no `rodar-web` publica outro site, e o monorepo precisa receber o mesmo commit antes de qualquer reenvio. Hoje os dois batem: não mexam mais sem necessidade.
- **Contato:** é um gmail pessoal no subdomínio `rodar-web-beta.vercel.app`. Não é regressão (é o estado de `aa1bf7b`, que o V1 simulado já contava), mas é o teto do V1 em "contato comercial" e "domínio próprio". Não tentem domínio novo hoje.
- **Fallback:** no HTML sem JavaScript, o H1 fica no `#rodar-texto`, escondido por `clip-path`. Tem o mesmo conteúdo da página visível, então **não é prompt injection**.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` ainda registra o `bbcdbe5` como "contato oficial em domínio próprio" e diz "nenhum gmail no HTML". As linhas 83 e 87 dizem "171 testes" (são 186). Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só mudaram o README e o `.idea`, conferido) |
| rodar-web | 5713b0f | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito agora; antes 15) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só mudaram o vídeo e o `.idea`/`.pyc`, conferido) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | **Volta a 6 (era 5), e *precisa de humano*.** O caminho em texto está no ar, ponta a ponta: home (200, 182 ms), painel DEMO com R$ 525, tour do app e OCOREN, e o `/health` está ok às 12h25 com o código do HEAD. O único canal comercial (`mailto:` do gmail) recebe mensagens. Não sobe a 7 porque a voz, o diferencial, segue sem sessão real desde 30/11 e o júri humano vai querer vê-la. Com a voz e a ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Mantém. O commit é cirúrgico, atualiza o e2e junto e foi levado ao monorepo no mesmo minuto (`9f6d557`). Contra: o e-mail continua repetido em 5 lugares sem constante única (o que permitiu a troca errada das 11h57), a raiz do monorepo não tem CI, o Keycloak não está ligado ao backend, `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas e o estado da demo fica em memória. A base: cerca de 515 testes no backend, 186 no web e 140 no mobile, OpenTofu/AWS, LiveKit Agents, SIP e SSE |
| H3 | Impacto | 8 | Mantém. O problema é o caminhão parado na doca, com aviso ao recebedor, estadia (Lei 11.442) e OCOREN, e as fontes são citáveis (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA: 91%). Está declarado "sem piloto". Não chega a 9 sem efeito medido com usuário real |
| H4 | Comunicação (apresentação na final) | 6 | Mantém, e *precisa de humano*: não vi o ensaio. O risco de "domínio próprio" no pitch caiu com o gmail de volta, desde que o deck não mostre `@rodar.com`. Com a demo ao vivo e um fecho com resultado e um pedido, vai a **7** |
| | **Total** | **28/40** | Passa dos 20, que já não contam na final. Vai de **27** (a voz cai no palco) a **30** (voz ao vivo e deck sem contradição). No desempate, H1 vem primeiro |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Os primeiros commits são de 22/11 (backend, web e mobile) e 26/11 (keycloak). O monorepo importou o histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI de 21-22/11 está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork. O monorepo responde ao `ls-remote` anônimo |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), o exemplo em `demo.py:144`, o placeholder `+5511999999999` (`dispatch.ts:216,446` e `docs/RODAR-telas/.../index.html:79`) e `rodar-logo.svg` (keycloak). O gmail é de um integrante do time, publicado por ele: não é dado de terceiro |
| X7 | Submissão até 30/11 | OK | O time está na final |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `aa1bf7b`, `bbcdbe5` e `5713b0f` são de 12/12, depois das 11h30 |
| X9 | Todos presentes na final | precisa de humano | Os quatro no local, ou justificativa aceita |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central. A dor é medida em horas e R$, não em saúde |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS.**
- X6, possíveis telefones ou CPF no backend, no web e no keycloak (no keycloak, falso positivo no SVG). Todos foram conferidos e são fictícios.
- README do keycloak: não tem seção de dependências e não separa o que é de terceiros. O README raiz do monorepo cobre as dependências, e o keycloak é protótipo fora da demo.
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, links de demo e vídeo e declaração do simulado presentes. A submissão está encerrada e o congelamento terminou.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: o monorepo `rodarglobal/rodar@9f6d557` tem o `5713b0f` que está no ar |
| S4 | Demo HTTPS no ar | OK: `/home` 200 com TTFB de 182 ms, `/health` ok. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok (`title`, description, H1 e primeira dobra) |
| Site: fatos com fonte citável | ok (`HOME_SOURCES`, sem mudança) |
| Site: transparência sobre o fictício e "sem piloto" | ok, e o "domínio próprio" que a ameaçava saiu |
| Site: `llms.txt`, fallback e HTTP 200 | ok (`/home` com TTFB de 182 ms; `/llms.txt` 200 às 12h23) |
| Site: contato comercial | ok (gmail que recebe; a regressão das 11h57 foi desfeita) |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok, nenhum código de produto mudou |
| Slides | não avaliado neste modo (use `/judge final`) |

## Maior retorno (até 14h30, e depois para o palco)

1. **Provar a voz agora, em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz** e uma ligação real para o celular de alguém do time), e gravar a tela como reserva para o palco. Se aparecer `voz_indisponivel`, recarreguem o crédito do provedor (configuração, sem commit). **H1 6→7 e H4 6→7 = +2.** Leva 10 min.
2. **Rodar `/judge final` com o deck v2 ajustado e o site atual, e reenviar uma vez até ~13h15** se a geral simulada passar de 6,81 + 0,3. A última simulada foi 7,90 com o e-mail `@rodar.com`; com o gmail, conte uns −0,02 (cerca de 7,88). Ajustes de deck que o `final-20261212-1203` pediu: "negociar" no lugar de "cobrar", R$ 2.102, 841 testes, "3 no ar" (o login é protótipo), "Sim, por OCOREN" na linha do TMS e um pedido no fecho. O último envio conta mesmo se for pior. **Protege V2 9,00 e sobe V3**, e para o júri humano vale **H4 +1**. Leva de 20 a 30 min.
3. **Se, e só se, for reenviar:** corrijam `rodar-web/README.md:42` ("nem transcrita") no `rodar-web`, levem ao monorepo no mesmo minuto e confiram que `ls-remote` e o site batem antes de clicar em enviar. Tira uma divergência README × código que o V2 lê. É 1 linha e 5 min. Se não forem reenviar, não façam push.

## Observações

- O `Organization.description` do JSON-LD ainda descreve o time ("Time do Hack Brasil 2026…"), não o produto. Não vale um push só por isso.
- O `Offer` diz R$ 100 por caminhão por mês, "em validação", igual ao deck v2. O custo da hora parada difere: o deck usa R$ 146/h, e o site cita R$ 226,95/h (DECOPE/NTC, ago/2026). Tenham a resposta "usamos o mais conservador" pronta para o palco.
- Centralizar o e-mail numa constante e gerar o `index.html` a partir dela fica para depois da final: hoje, cada push muda o link ao vivo.
- Domínio próprio (`.com.br` com MX) resolveria o contato e o subdomínio `*.vercel.app`, mas a propagação de DNS e o certificado não cabem com segurança até 14h30.
- Depois da final, rodem `/registrar` para web, backend e mobile: os três `repos/*/STATUS.md` estão atrasados.
