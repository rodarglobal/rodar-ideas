# Judge: RODAR (projeto, final presencial), 2026-12-12 14:09

Gatilho: push na main de rodar-web 65c091c por HenryFacens.
Repositórios avaliados (clonados em ../): rodar-backend c970cbd, rodar-web 65c091c, rodar-mobile 10e2dfa, rodar-keycloak b9b5639.

**Nota estimada: 28 / 40** (final exige 20; a final zera a fase online, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 3 RISCOS (carta da Tquiper sem prova; Heineken sem prova; X1, histórico importado no monorepo), 2 *precisa de humano* (X9 e X4) · Regressões: nenhuma

**Comparação com o relatório anterior** ([judge-20261212-1357](judge-20261212-1357.md), 28/40): **a nota não muda (0)**. A tração melhora no papel, e no mesmo commit entram duas contradições novas. Entrou um commit no `rodar-web`, o `65c091c` (14:07:11 −03, 3 arquivos, +12/−11), e ele só mexe em texto:
- "Ainda não há piloto" sai. No lugar entra "o dono da Tquiper Equipamentos e Locações assinou uma carta de intenção para um piloto de 4 semanas com 5 veículos", com as ressalvas "ainda sem cliente pagante" e "o piloto ainda não começou" (README, `evidence/validacao-campo.md`, `home.ts` pt/en);
- o código e os testes não mudaram: 188/188 segundo o score do repo.

O backend, o mobile e o keycloak não mudaram.

**Congelamento (X8):** o `65c091c` foi feito em 12/12/2026 às **14:07:11 −03**, depois das 10h de 12/12, dentro da janela da final (10h às 14h30). O congelamento já tinha acabado, então **X8 OK**. Faltam 21 min para as 14h30.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (14:07, `65c091c`) dá **16/20** (H1 8, H2 8) e foi feito sobre o HEAD. Aceito.
- `repos/rodar-backend/score.md` é de 30/11, no `cf667a3`, anterior ao HEAD `c970cbd`. Até o HEAD só mudaram README, `.idea` e `.gitignore`. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` é de 30/11, no `647743f`, anterior ao HEAD `10e2dfa`. Até o HEAD só mudaram o link do vídeo, `.idea`, `.pyc` e `.gitignore`. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`) não tem score próprio. Mantenho a estimativa de **10/20**.

**Conferido às 14h09 (−03):**
- `/home` responde **200**, com TTFB de 77 ms e 25.002 B. O HTML cita "Tquiper" e traz "Carta de intenção assinada: piloto de 4 semanas com 5 veículos." Não tem mais "Ainda não há piloto". O `/llms.txt` cita a Tquiper 3 vezes. **O site no ar serve o `65c091c`.**
- O monorepo enviado, `rodarglobal/rodar`, tem HEAD `8db16af` (merge da subtree `df80edd`, 14:07:16). Os hashes de `rodar-web/README.md`, `evidence/validacao-campo.md` e `src/assets/locales/home.ts` são iguais aos do `65c091c`. **O código enviado e o site no ar batem.**
- A voz não foi testada.

## Alertas

- **RISCO (dado apresentado como real sem fonte): não há prova da carta de intenção.** A linha 32 de `evidence/validacao-campo.md` diz só "dez/2026", sem dia. Também faltam anexo, trecho da carta, metas e data de início do piloto, e o registro de que a Tquiper autorizou ser citada. A Heineken tem "citação autorizada por escrito", e a Tquiper não tem nada parecido. É a primeira afirmação de tração além da validação do problema, e veio às 14:07, 23 min antes do fim do envio. Para um jurado desconfiado, isso parece ajuste para o júri. Se a carta existe, registrem o dia, o escopo e a autorização. Se não existe por escrito, **tirem o texto**.
- **Contradição nova no mesmo arquivo (custa −1 em V3 se for para o deck, e confunde a Firecrawl).** A linha 44 de `validacao-campo.md` ainda diz "**Nenhum deles é cliente, parceiro ou piloto**". A tabela logo acima, na linha 32, lista a Tquiper com um piloto assinado. A mesma linha 44 diz "não citamos nomes… da transportadora", e a Tquiper aparece com nome.
- **Contagem errada:** "ouvimos **quatro** pontos da cadeia" (`validacao-campo.md:3`, `home.ts:178` e a versão em inglês) não conta o quinto ator, que é um potencial cliente.
- **O "Próximo passo" não fala do piloto assinado** (`validacao-campo.md:62`). Ele propõe o piloto "aos dois recebedores" e não diz quando começa o da Tquiper nem quais são as metas.
- **Contradição de privacidade, sem mudança:** a linha 9 diz "não citamos as empresas nem as pessoas… Não guardamos nome, telefone nem cargo". O arquivo cita Heineken, Tquiper, o coordenador e o "dono".
- **O primeiro cliente fora do perfil (H3):** a "Tquiper Equipamentos e Locações" tem 5 veículos e não se apresenta como transportadora. O site mira frotas de 40 a 50 caminhões, e o SOM é de 20 × 50. O júri de growth e economia vai perguntar se esse é o cliente ideal e se ela espera em doca. Tenham uma frase pronta sobre o que a Tquiper transporta.
- **A carta está escondida.** O card `sector` (`home.ts:209-211`) junta a carta com as respostas do SETCESP e da transportadora. O fato mais forte da seção ficou no card mais fraco.
- **RISCO (X6, baixo):** "o dono da Tquiper" identifica uma pessoa pelo cargo numa empresa pequena, e não há autorização declarada. A Heineken tem autorização. Sem nome, CPF ou telefone, fica como OK com ressalva.
- **Deck × site:** se o deck enviado ainda diz "sem piloto" (honestidade elogiada no slide 5 do v5, [tentativa 2](../final/tentativa-2.md)), site e deck se contradizem, o que custa −1 em V3. Se o deck passou a citar a carta, o C7 sobe. Confiram qual versão vai no envio.
- **A Heineken continua sem prova no repo** (RISCO, sem mudança desde 13h57). Não falta só a cópia da autorização: falta também o resumo agregado das 20 respostas.
- **RISCO, X1:** o monorepo tem histórico importado por subtree, por orientação da organização (Discord, 30/11). Levem o print.
- **Precisa de humano, X9:** o `HACKATHON.md:75` registra 4 credenciados e 3 presentes. Falta a justificativa aceita da quarta pessoa.
- **Precisa de humano, X4:** o monorepo e os quatro repositórios ficam públicos até 15/12.
- **Precisa de humano, H1:** a voz, que é o diferencial, não tem sessão real registrada desde 30/11.
- **A simulação do `/judge final` está velha.** A última (12h35, 7,91) avaliou o site em `b3a313f`. Desde então entraram cinco commits de texto, este incluído.
- **Ainda vale:** o `rodar-web/README.md:42` diz que a fala da demo "não é gravada nem transcrita", e o backend transcreve no canal `fala_demo`.
- **STATUS desatualizado:** o `repos/rodar-web/STATUS.md` para no `5713b0f` (12h20, 186 testes). Os outros `repos/*/STATUS.md` são de 28 a 30/11. Quem corrige é o time, com `/registrar`.

## Nota por repositório

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | c970cbd | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até o HEAD só README e `.idea`) |
| rodar-web | 65c091c | 8 | 8 | **16** | `repos/rodar-web/score.md` (refeito às 14h07 sobre o HEAD) |
| rodar-mobile | 10e2dfa | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até o HEAD só o link do vídeo e `.idea`/`.pyc`) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | estimativa do judge projeto: protótipo fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Igual, e *precisa de humano*. O caminho em texto está no ar ponta a ponta: `/home` responde 200 em 77 ms, com o painel DEMO (R$ 525), o tour do app e o OCOREN. O `65c091c` só muda texto. A voz não tem sessão real desde 30/11. Com voz e ligação ao vivo no palco, vai a **7** |
| H2 | Implementação técnica | 8 | Igual. O texto sai de uma fonte só (`home.ts`) para a página, o fallback e o `llms.txt`: a carta chegou aos três sem tocar em código, e o monorepo `8db16af` bate por hash com o site. São 188/188 testes no web, cerca de 515 no backend e 140 no mobile, com OpenTofu/AWS, LiveKit Agents, SIP e SSE. Contra: nenhuma CI na raiz do monorepo, `MobileWebDemoPage.tsx` com cerca de 1.200 linhas e o Keycloak fora do backend |
| H3 | Impacto | 8 | Igual. A dor da doca tem fontes citáveis: IER 2025 (5h09 de média e 11h40 nos CDs), CNTA (91%), Lei 11.442 e a pesquisa de 14 em 20 em Itu. A carta de piloto subiria a tração, mas não passa a 9 por quatro motivos: a escala exige efeito medido, e o piloto não começou; a carta não tem prova; contradiz a linha 44 ("nenhum deles é piloto"); e o primeiro cliente (5 veículos, locação de equipamentos) está fora do perfil de frota que o próprio site define |
| H4 | Comunicação (apresentação na final) | 6 | Igual, e *precisa de humano*. Com a demo ao vivo e um deck que use **as mesmas palavras** do site ("carta de intenção, piloto ainda não começou, sem cliente pagante"), vai a **7**. Se o deck disser "sem piloto" e o site "piloto assinado", cai para 5 na pergunta do júri |
| | **Total** | **28/40** | Passa dos 20, que já não contam na final. Faixa: **27** (voz caindo no palco, ou carta questionada sem prova) a **30** (voz ao vivo e a carta mostrável). Desempate: H1, depois H3 |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| — | Fraude ou prompt injection (final) | **RISCO** | Não há texto escondido nem instrução para robô: o fallback é visível. O risco é de afirmação sem prova: Heineken (quatro versões no histórico) e agora a carta da Tquiper, publicada 23 min antes do fim do envio |
| X1 | Repo novo, sem fork nem histórico importado | **RISCO** | Os primeiros commits são de 22/11 (backend, web e mobile) e 26/11 (keycloak). O monorepo usa subtree, por orientação da organização |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O AvisAI, de 21 e 22/11, está declarado |
| X3 | Licença | OK | MIT nos quatro |
| X4 | Públicos até 15/12 | OK hoje / precisa de humano até 15/12 | Os quatro são públicos e não são fork. O monorepo clona anônimo (`8db16af`) |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros | OK, com RISCO baixo | Os 5 RISCOS do `check-rules` são fictícios ou falso positivo: `+5511900000001` e `+5519900000002` (seed, `.env.example`, `settings.py`, `demo.py`), o placeholder `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas/.../index.html:79`) e `rodar-logo.svg` (keycloak, falso positivo do regex no path do SVG). Fora do script: "o dono da Tquiper" e "o coordenador da Heineken" identificam pessoas pelo cargo, e só a Heineken tem autorização declarada |
| X7 | Submissão até 30/11 | OK | É finalista |
| X8 | Nenhum commit de 01/12 até as 10h de 12/12 | OK | `65c091c` às 14:07:11 −03 de 12/12, **depois das 10h**, na janela da final. Backend e mobile: 11:30 de 12/12 |
| X9 | Todos presentes na final | precisa de humano | `HACKATHON.md:75`: 4 credenciados e 3 presentes. Precisa de justificativa aceita |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor e central, em horas e R$ |

Resumo do `sh scripts/check-rules.sh`: **0 FALHAS e 5 RISCOS**, os mesmos de 13h57.
- X6: os telefones do backend e do web são fictícios, e o SVG do keycloak é falso positivo.
- O README do keycloak não tem seção de dependências nem separa terceiros. O README raiz do monorepo cobre os dois pontos, e o keycloak é um protótipo fora da demo.
- OK: X1, X3 e X4 nos quatro repos. Nenhum `.env` nem credencial versionados, e a main está em dia. Backend, web e mobile têm links de demo e vídeo e declaram o que é simulado. O script diz "submissão encerrada; congelamento terminou", o que confere com a janela da final.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, porque é finalista) |
| S2 | Trilha | OK |
| S3 | Repositório | OK: o monorepo `rodarglobal/rodar@8db16af` contém o `65c091c` que está no ar (3 arquivos conferidos por hash) |
| S4 | Demo HTTPS no ar | OK: `/home` responde 200, com TTFB de 77 ms. A voz *precisa de humano* |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Pontos fortes preservados

| Ponto forte | Status |
|---|---|
| Site: proposta de valor específica | ok |
| Site: fatos com fonte citável | ok (`HOME_SOURCES` não mudou) |
| Site: transparência sobre o fictício e "sem piloto" | ok, com ressalva. "Sem piloto" virou "o piloto ainda não começou; nenhuma operação real usou a RODAR até 12/12/2026" e "sem cliente pagante". Continua honesto **se a carta existir**. Se não existir, vira a REGRESSÃO mais cara do projeto (dado fictício apresentado como real) |
| Site: `llms.txt`, fallback e HTTP 200 | ok (200, 77 ms, o `llms.txt` atualizado) |
| Repo: arquitetura modular, testes, SSE e voz, IaC e docs | ok, nenhum código mudou |
| Slides | não avaliados neste modo (use `/judge final`) |

## Maior retorno (até 14h30, restam 21 min; depois, para o palco)

1. **Registrar a prova da carta ou tirar a afirmação (5 a 10 min, web e monorepo no mesmo push).** Em `validacao-campo.md:32`, ponham o dia da assinatura, o escopo (rota, recebedor e metas), a data de início e "a Tquiper autorizou a citação". Na linha 44, troquem "Nenhum deles é cliente, parceiro ou piloto" por "Nenhum deles é cliente pagante; a Tquiper assinou carta de intenção de piloto". Na linha 3 e em `home.ts:178` (pt e en), troquem "quatro" por "cinco". Isso protege o **H3 8** e evita −1 de contradição no V3. Se não houver tempo para push e envio, **não mexam**: a carta ajuda mais do que a contradição custa.
2. **Rodar `/judge final` com o site `65c091c`, o monorepo `8db16af` e o deck que vai ser enviado, e reenviar uma vez antes das 14h30** só se a geral simulada passar de 6,81 + 0,3 e houver crédito. A carta de intenção responde à crítica do Gemini ("faltam pilotos, cartas de intenção", [tentativa 2](../final/tentativa-2.md)), mas só sobe o V3 se estiver **no deck** e sem contradizer o "sem piloto" do slide 5. Um envio pior substitui o melhor. Depois do envio, nenhum push. Leva de 10 a 15 min.
3. **Provar a voz em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz**, mais uma ligação real) e gravar uma tela de reserva para o palco. Se aparecer `voz_indisponivel`, recarreguem o crédito do provedor, que é configuração e não commit. **H1 6→7 e H4 6→7 = +2.** Leva 10 min e pode ser feito depois das 14h30, até o pitch.

## Observações

- Em uma hora e meia, cinco commits mudaram a mesma seção "Em campo". A carta pode ser real. Mesmo assim, o histórico público mostra um texto sendo ajustado à medida que o júri cobra. A regra é **uma versão só**, a mesma no site, no `llms.txt`, no README, em `evidence/` e no deck, e nenhum push depois do envio.
- Para o palco, tenham pronta uma resposta de 20 s: "A Tquiper tem 5 veículos e [o que transporta]; é o piloto de 4 semanas para medir a espera antes e depois. O cliente-alvo segue sendo a frota de 40 a 50 caminhões."
- Custo da hora parada: o deck usa R$ 146/h, e o site, R$ 226,95/h (DECOPE/NTC). Resposta pronta: "usamos o mais conservador".
- Depois da final, rodem `/registrar` para web, backend e mobile.
