# Judge: RODAR (projeto, final presencial), 2026-12-12 13:13

Gatilho: push na main de rodar-web 30ef756 por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend c970cbd, rodar-web 30ef756, rodar-mobile 10e2dfa, rodar-keycloak b9b5639.

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 1 RISCO (X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · Regressões: nenhuma

**Comparação com o relatório anterior** ([judge-20261212-1225](judge-20261212-1225.md), 28/40): a nota fica igual. Desde lá entraram dois commits no `rodar-web`, os dois dentro da janela da final: `b3a313f` (12:26) e `30ef756` (13:11), com 10 arquivos (+277/−60). O backend, o mobile e o keycloak não mudaram.
- **Resolvidos, todos do lado do site (V1), não da rubrica H1-H4:**
  - o fallback `#rodar-texto` deixa de usar `clip-path` e fica visível. No HTML da `/home` sem JavaScript há 0 ocorrências de `clip-path`, e o H1 é o mesmo da tela ("Seu caminhão ficou 11h40 na doca. Agora isso tem registro.");
  - cada tela tem HTML próprio (`vite.config.ts:63-83`, `dist/rotas/*.html`), com title, canonical, OG e H1 da tela;
  - o `robots.txt` cita 12 robôs pelo nome (491 B, 200).
- **Novo, evidência de campo (H3):** `evidence/validacao-campo.md` passa de 2 recebedores para 7 linhas: a indústria (o tempo do caminhão na fábrica é um indicador com meta), 3 motoristas, 2 respostas de formulário, o SETCESP (explica como o IER mede as 11h40 e oferece uma conversa com um diretor) e uma transportadora que pediu ligação. Tudo anônimo e rotulado "validação do problema, não uso do produto". É mais forte que antes, mas ainda não é efeito medido, então H3 fica em 8.
- **Resolvido, aderência (V2):** o monorepo `rodarglobal/rodar` está em `91b3eb7` (16:11Z, `git ls-remote` às 13h14). Os hashes de `rodar-web/public/robots.txt`, `vercel.json`, `evidence/validacao-campo.md`, `src/features/home/staticContent.ts` e `vite.config.ts` em `raw.githubusercontent` de `91b3eb7` são iguais aos do `30ef756`. O código enviado e o site no ar batem.
- **Continua:** `rodar-web/README.md:42` diz que a fala na ligação da demo "não é gravada nem transcrita", e o backend transcreve no canal `fala_demo`.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (13:11, `30ef756`): **16/20** (H1 8, H2 8). Foi refeito sobre o HEAD. Aceito, e reconferi a produção.
- `repos/rodar-backend/score.md` (30/11, `cf667a3`): é anterior ao HEAD `c970cbd`, mas de lá para cá só mudaram o README, o `.idea` e o `.gitignore` (conferido às 11h40, 11h59 e 12h25, e o HEAD não mudou). Mantenho **16/20**. O `/health` segue com `sha: 0ad28e5`, sem diff de `backend/` até o HEAD.
- `repos/rodar-mobile/score.md` (30/11, `647743f`): é anterior ao HEAD `10e2dfa`, mas só mudaram o link do vídeo, o `.idea`, um `.pyc` e o `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não mudou. Mantenho a estimativa de **10/20**.

**Conferido às 13h14 (−03):**
- `/home`: 200, TTFB 42 ms, 23.306 B. `/dashboard/mobile-demo`: 200, 3.948 B. `/robots.txt`: 200, 491 B. `/llms.txt`: 200, 16.066 B.
- `/health` do backend: `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado`, `demo_ligacao` e `auth_obrigatoria` todos `true`.
- A voz não foi testada. O `/health` não mede o crédito do provedor.

## Alertas

- **Precisa de humano, X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes. O `HACKATHON.md` registra "4 credenciados e 3 pessoas presentes": se um faltar, precisa de justificativa aceita pela organização.
- **RISCO, X1 (histórico importado):** o monorepo veio por `git subtree`, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Precisa de humano, H1:** a voz não tem sessão real registrada desde 30/11, e é o diferencial do pitch. Testem em aba anônima antes do palco.
- **A simulação do `/judge final` está velha:** a de 12h35 (7,91) avaliou o site em `b3a313f` e o monorepo em `429afbf`. O `30ef756` muda o que o V1 lê (fallback visível, robôs pelo nome, H1 por rota e prova social nova). Rodem `/judge final` de novo antes de gastar um crédito. O prazo de reenvio que o STATUS sugeria (~13h15) passou: o limite real é 14h30.
- **Risco pequeno (UX), novo:** o fallback agora é visível e fica dentro do `#root`. Até o React montar, quem abre a página vê o texto sem estilo. Com TTFB de 42 ms quase não se nota, mas em 4G lento pode piscar. Olhem uma vez no celular com a rede limitada.
- **Ainda vale:** `rodar-web/README.md:42` ("não é gravada nem transcrita") contradiz o canal `fala_demo` do backend. É texto e não quebra a demo, mas o V2 pode ler como divergência entre README e código.
- **Depois do último envio, nenhum push.** Cada push no `rodar-web` publica outro site, e o monorepo precisa receber o mesmo commit antes de um reenvio. Hoje os dois batem.
- **Contato:** é um gmail pessoal no subdomínio `rodar-web-beta.vercel.app`, agora com a nota honesta em `introAfter` (o e-mail institucional fica para o primeiro piloto). Não é regressão, e é o teto do V1 em "contato comercial" e "domínio próprio".
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` para no `5713b0f` (12h20) e registra "186/186 unit". Faltam `b3a313f`, `30ef756` e os 188 testes. Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só mudaram o README e o `.idea`, conferido) |
| rodar-web | 30ef756 | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito às 13h11, igual ao anterior) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só mudaram o vídeo e o `.idea`/`.pyc`, conferido) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. Protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém, e *precisa de humano*. O caminho em texto está no ar ponta a ponta: home (200, 42 ms), painel DEMO com R$ 525, tour do app e OCOREN, e o `/health` está ok às 13h14 com o código do HEAD. Cada tela agora responde com o seu HTML (`/dashboard/mobile-demo` 200). Não sobe a 7 porque a voz, o diferencial, segue sem sessão real desde 30/11. Com a voz e a ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Mantém. O gerador de HTML por rota sai das mesmas fontes de texto, quebra o build se uma meta sumir e tem teste (188/188 no web). Foi levado ao monorepo (`91b3eb7`) com os arquivos idênticos. Contra: o e-mail repetido em 5 lugares, o `SITE_URL` duplicado (`vite.config.ts:312` e `staticContent.ts`), os títulos de rota escritos à mão, nenhuma CI na raiz do monorepo, o Keycloak fora do backend, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas e o estado da demo em memória. A base: cerca de 515 testes no backend, 188 no web e 140 no mobile, OpenTofu/AWS, LiveKit Agents, SIP e SSE |
| H3 | Impacto | 8 | Mantém, com prova mais forte. O problema é o caminhão parado na doca, com aviso ao recebedor, estadia (Lei 11.442) e OCOREN, e as fontes são citáveis (IER 2025: 5h09 de média e 11h40 nos CDs; CNTA: 91%). Agora a `evidence/validacao-campo.md` tem 4 pontos da cadeia, a métrica da indústria e a explicação do SETCESP sobre a metodologia do IER. Está declarado "sem piloto". Não chega a 9 sem efeito medido com usuário real |
| H4 | Comunicação (apresentação na final) | 6 | Mantém, e *precisa de humano*: não vi o ensaio. A frase da indústria ("só perde para o inventário") e o SETCESP são munição nova para o pitch. Com a demo ao vivo e um fecho com resultado e pedido, vai a **7** |
| | **Total** | **28/40** | Passa dos 20, que já não contam na final. Vai de **27** (a voz cai no palco) a **30** (voz ao vivo e deck sem contradição). No desempate, H1 vem primeiro |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Os primeiros commits são de 22/11 (backend, web e mobile) e 26/11 (keycloak). O monorepo importou o histórico por subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI de 21-22/11 está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork. O monorepo responde ao `ls-remote` anônimo |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), o exemplo em `demo.py:144`, o placeholder `+5511999999999` (`dispatch.ts:216,446` e `docs/RODAR-telas/.../index.html:79`) e `rodar-logo.svg` (keycloak). As vozes de campo novas não têm nome de pessoa nem de empresa (`validacao-campo.md`, *Privacidade*). O gmail é de um integrante do time |
| X7 | Submissão até 30/11 | OK | O time está na final |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `b3a313f` (12:26) e `30ef756` (13:11) estão na janela da final |
| X9 | Todos presentes na final | precisa de humano | Os quatro no local, ou justificativa aceita |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central. A dor é medida em horas e R$, não em saúde. A evidência nova reforça: a espera na fábrica é indicador logístico com meta |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS**, os mesmos de 12h25.
- X6, possíveis telefones ou CPF no backend, no web e no keycloak (no keycloak, falso positivo no SVG). Todos foram conferidos e são fictícios.
- README do keycloak: não tem seção de dependências e não separa o que é de terceiros. O README raiz do monorepo cobre as dependências, e o keycloak é protótipo fora da demo.
- OK: X1, X3 e X4 nos quatro. Nenhum `.env` nem credencial versionados, main em dia com o remote, links de demo e vídeo e declaração do simulado presentes. A submissão está encerrada e o congelamento terminou.
- Prompt injection: OK. O fallback agora é visível, repete o conteúdo da página e não traz instrução para robô.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: o monorepo `rodarglobal/rodar@91b3eb7` tem o `30ef756` que está no ar (arquivos conferidos por hash) |
| S4 | Demo HTTPS no ar | OK: `/home` 200 com TTFB de 42 ms, `/health` ok. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok (`title`, H1 e primeira dobra) |
| Site: fatos com fonte citável | ok (`HOME_SOURCES`, sem mudança), e o SETCESP agora explica a metodologia do IER |
| Site: transparência sobre o fictício e "sem piloto" | ok (as vozes de campo vêm rotuladas como "não é uso do produto" e "não é endosso") |
| Site: `llms.txt`, fallback e HTTP 200 | ok, e o fallback deixou de ser escondido |
| Repo: arquitetura modular, testes, SSE/voz, IaC e docs | ok, nenhum código de backend ou mobile mudou |
| Slides | não avaliado neste modo (use `/judge final`) |

## Maior retorno (até 14h30, e depois para o palco)

1. **Provar a voz agora, em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz** e uma ligação real para o celular de alguém do time), e gravar a tela como reserva para o palco. Se aparecer `voz_indisponivel`, recarreguem o crédito do provedor (configuração, sem commit). **H1 6→7 e H4 6→7 = +2.** Leva 10 min.
2. **Rodar `/judge final` agora, com o site em `30ef756`, o monorepo em `91b3eb7` e o deck v2, e reenviar uma vez antes de 14h30** se a geral simulada passar de 6,81 + 0,3. A simulação de 12h35 (7,91) não viu o `30ef756`, que deve subir o V1 (fallback visível, robôs pelo nome, H1 por rota e prova social nova). O último envio conta mesmo se for pior. **Para o júri humano, deck alinhado vale H4 +1.** Leva de 15 a 25 min.
3. **Se, e só se, for reenviar:** corrijam `rodar-web/README.md:42` ("nem transcrita"), levem ao monorepo no mesmo minuto e confiram por `ls-remote` e hash antes de clicar em enviar. Tira uma divergência README × código que o V2 lê. É 1 linha e 5 min. Se não forem reenviar, não façam push.

## Observações

- No pitch, usem a evidência nova: "para a indústria, a espera do caminhão só perde para o inventário" e "o SETCESP explicou como mede as 11h40". Digam sempre que é validação do problema, sem piloto, para não contradizer a transparência do site.
- Um depoimento autorizado, com cargo e empresa, valeria mais no V1 do que mais linhas anônimas. Não cabe com segurança até 14h30.
- O `Offer` do JSON-LD diz R$ 100 por caminhão por mês, "em validação". Confiram se o deck usa o mesmo número. O custo da hora parada difere entre deck (R$ 146/h) e site (R$ 226,95/h, DECOPE/NTC): tenham pronta a resposta "usamos o mais conservador".
- O `Organization.description` do JSON-LD ainda descreve o time, e não a empresa. Não vale um push só por isso.
- Depois da final, rodem `/registrar` para web, backend e mobile.
