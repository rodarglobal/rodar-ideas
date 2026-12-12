# Judge: RODAR (projeto, final presencial), 2026-12-12 11:26

Gatilho: `/judge projeto` manual no dia da final, a pedido do time.
Árvore avaliada: o **monorepo submetido** [rodarglobal/rodar](https://github.com/rodarglobal/rodar) em `de6a288` (30/11 23:09:27 −03), clonado em `/home/user/rodarglobal/rodar`, com 391 commits e as pastas `rodar-backend`, `rodar-web`, `rodar-mobile` e `rodar-keycloak` (`git subtree`, sem squash). Também foram avaliados o pitch da final (PDF de 9 slides, resumo do time) e o site no ar.

**Nota estimada: 28 / 40** (final exige 20; **a final zera a fase online**, item 9.3) · Trilha: enquadra · Eliminatórios: 0 FALHAS, 2 RISCOS (X1 por histórico importado no monorepo, X8 se houver commit hoje), 3 *precisa de humano* (X9: os quatro presentes; X2; X4 até 15/12)

Hoje é a final. O prazo de submissão (30/11 23h59) passou e a submissão está fechada. A partir daqui, o que muda a nota é o **pitch e a demo ao vivo**, e nada disso exige commit.

**Comparação com o relatório anterior** ([judge-20261130-2312](judge-20261130-2312.md), 27/40): **+1, e só em H4.** O código é o mesmo. Na fase online, o H4 era o vídeo, que eu não vi (5). Na final, o H4 é a apresentação, e o pitch que recebi tem gancho pessoal, números com fonte e um modelo de receita, o que leva a 6. Ainda não chega a 7: a demo está num print e o fechamento é uma URL, não um resultado.

Ponto de partida, conferido:
- `repos/rodar-web/score.md` (30/11 23h11, `559ca8a`): **16/20**. `559ca8a` está dentro do monorepo, e é o mesmo código. Aceito.
- `repos/rodar-backend/score.md` (30/11 19h40, `cf667a3`): é anterior a `d931156`, o que entrou no monorepo. A diferença é só o README, conferida em 30/11. Mantenho **16/20**.
- `repos/rodar-mobile/score.md` (30/11 19h53, `647743f`): é anterior a `cfc85a8`. A diferença é só o link do vídeo. Mantenho **14/20**.
- `rodar-keycloak` (`b9b5639`): agora faz parte da submissão, porque está no monorepo. Mantenho a estimativa de **10/20**. O README raiz o chama de "protótipo pendente", e isso é honesto.
- Os três score.md têm 12 dias. Não os refiz, porque nenhum código mudou: o último commit do monorepo é `de6a288`, de 30/11 23:09:27, tanto na data de autor quanto na de commit, e não há nada depois de 23h59.

**Conferido às 11h28 (−03):**
- Na Vercel, `/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` responderam **200**.
- Não verifiquei o backend (`d3fy4m7zwukr3x.cloudfront.net/health` e `/docs`): o host está bloqueado pela rede desta sessão. Também não verifiquei o YouTube nem a API do GitHub pelo mesmo motivo. O clone anônimo do monorepo funcionou, então ele é público.
- O site aponta o código para `github.com/rodarglobal/rodar-web` (`staticContent.ts:14`, `/llms.txt`), o repositório separado, e não para o monorepo submetido. Ver *Alertas*.
- A home não mostra nota, judge nem avaliação.

## Alertas

- **Precisa de humano, X9:** os **quatro** (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final. Uma falta só é aceita com justificativa (item 8.5). É o único item que hoje ainda pode desclassificar sem depender de código.
- **RISCO, X8:** o regulamento congela os repositórios de 01/12 a 12/12, e a final é hoje. A frase "o time termina o projeto no local" do cronograma **não** é autorização explícita para commitar. Até a organização dizer o contrário, por escrito ou em voz alta no local, **nenhum commit nem push** em `rodarglobal/rodar` ou nos repositórios separados. Isso vale também para push de CI e para o `judge.yml`.
- **RISCO, X1 (histórico importado):** a regra 6.1 diz "repositório anterior, fork ou **histórico importado** desclassifica". O monorepo foi criado em 30/11 e importou, com `git subtree`, o histórico dos quatro repositórios. O espírito da regra está atendido: todo o histórico é de 22/11 em diante, e a orientação veio da própria organização (Matheus Pagani, Discord, 30/11, registrado em `repos/rodar-web/decisoes.md`). Mesmo assim, **levem o print da mensagem do Discord** no celular. Se um jurado perguntar, a resposta deve levar 10 segundos.
- **Precisa de humano, X4:** o monorepo **e** os quatro repositórios separados têm de continuar públicos até 15/12. O site aponta para o `rodar-web` separado, e o monorepo aponta para os separados como "Original". Não arquivem, não apaguem e não tornem privado nenhum deles.
- **Pitch: "326 testes" não bate com o código.** O README raiz do monorepo declara **841** (515 no backend, 186 no web e 140 no mobile). A contagem estática confere com isso: 412 `def test_` no backend, mais 11 arquivos com `parametrize`; 173 `test(` no web, mais 5 e2e no Playwright; 131 `it/test` no mobile, mais `.each`. O número 326 é igual a 186 + 140 e **deixa o backend de fora**. Um jurado de dados que abrir o README vai ver dois números diferentes. Troquem o número no slide (slide não é commit).
- **Precisa de humano, H1:** a voz e o backend na AWS não foram provados desde 30/11, e o crédito do LiveKit e da OpenAI já tinha acabado naquela manhã. Ninguém registrou uma sessão de voz real na versão publicada. Doze dias depois, o crédito, a conta da AWS ou o teto de 20 ligações por dia podem ter mudado. Testem antes de subir ao palco.
- **Ainda vale:** `rodar-web/README.md:42` diz que a fala "não é gravada nem transcrita", mas o backend transcreve no canal `fala_demo`. Se um jurado de dados perguntar sobre privacidade, digam isso antes que ele leia.
- **Pitch, slide 3 (foto da família):** não é X6. A regra fala de **dados pessoais reais de terceiros na demo**, e a foto não está na demo nem no código. É do próprio apresentador, com os pais nomeados. Só confirmem que os pais autorizaram o uso do nome e da imagem num evento público e filmado.

## Nota por repositório (todas as pastas estão dentro do monorepo `de6a288`)

| Repo | Commit | H1 | H2 | Total /20 | Fonte |
|---|---|---|---|---|---|
| rodar-backend | d931156 | 7 | 9 | **16** | `repos/rodar-backend/score.md` (`cf667a3`; até `d931156` só mudou o README) |
| rodar-web | 559ca8a | 8 | 8 | **16** | `repos/rodar-web/score.md` (`559ca8a`) |
| rodar-mobile | cfc85a8 | 7 | 7 | **14** | `repos/rodar-mobile/score.md` (`647743f`; até `cfc85a8` só mudou o link do vídeo) |
| rodar-keycloak | b9b5639 | 4 | 6 | **10** | Estimativa do judge projeto. O README raiz o declara protótipo, fora da demo |

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 6 | Mantém, e *precisa de humano*. O caminho em texto, ponta a ponta, está no ar: home, painel DEMO com R$ 525 desde o primeiro segundo, tour do app e OCOREN, com as cinco rotas da Vercel em 200 às 11h28. Na final, o júri vê a demo **ao vivo, nas mãos do time**: se "Começar com voz" e a ligação para o celular de um jurado funcionarem no palco, vai a **7**. Se o backend ou a voz caírem e só sobrar o modo DEMO, cai para **5**. O backend não foi verificado hoje (host bloqueado nesta sessão) |
| H2 | Implementação técnica | 8 | Mantém. É o mesmo código. Backend em camadas, com cerca de 515 testes, tetos no Postgres, Alembic e OpenTofu (ECS, RDS, CloudFront). Web com cerca de 186 testes e e2e no Playwright. Mobile com cerca de 140 testes, outbox offline e e2e em aparelho. LiveKit Agents, SIP, SSE e EDI OCOREN são integrações não triviais. Contra: a CI não roda no monorepo, porque os workflows estão dentro das pastas e só rodam nos repositórios originais; o estado da demo fica em memória; `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas; o Keycloak não está ligado ao backend. Um jurado que só abrir o monorepo não vê nenhum check verde |
| H3 | Impacto | 8 | Mantém. O problema e o público estão dentro da trilha: caminhão parado na doca, aviso ao recebedor, estadia (Lei 11.442) e OCOREN para o TMS. Os números têm fonte: IER 2025 IPTC/SETCESP (média de 5h09 e 11h40 nos CDs) e CNTA 2025 (91%). A conta fecha em R$: R$ 525 por entrega e cerca de R$ 113 mil por mês numa frota de 50. Os relatos de campo estão declarados como "relatos, não medições, sem piloto". Não sobe para 9 sem efeito medido. **Risco de cair para 7 no pitch:** no slide 4, os 91% aparecem sem o recorte ("autônomos que esperam mais de 5 h"; amostra não probabilística). O slide 8 compara R$ 100 por caminhão por mês com R$ 146 por hora parada, unidades diferentes e uma base da NTC de 2016. Nenhum slide diz **quem fica com os R$ 525**. Com um júri de economia e dados, essas três perguntas são previsíveis |
| H4 | Comunicação (apresentação na final) | 6 | *Precisa de humano.* A nota vem dos slides, e o ensaio não foi visto. A favor: o problema está em uma frase no slide 1, há um gancho pessoal memorável (o pai e a mãe), os números têm fonte e o fluxo cabe em 3 passos ("motorista fala → doca sabe antes → central só decide"). Contra, por isso não chega a 7: (1) a demo é um **print** no slide 7, e a rubrica pede "produto ao vivo"; (2) o fechamento é uma **URL**, não um resultado; (3) o slide 2 traz **14h** parado, número que não está nas fontes (11h40 é o dos CDs), sem dizer que é a história do pai; (4) tem jargão para quem nunca viu uma doca: "R$ 2,50/t·h", "franquia", "CCO", "NTC", "Lei 11.442" sem tradução; (5) os 326 testes contradizem os 841 do README. Com a demo de voz ao vivo e um slide final de resultado, vai a **7**. Com uma ligação ao vivo para o celular de um jurado e uma história amarrada do pai ao R$ 525, **8** |
| | **Total** | **28/40** | Passa dos 20 com folga, e esses 20 não valem mais nada: a final zera a nota da fase online. Fica entre **26** (voz e backend caem, pitch com print) e **30-31** (voz ao vivo, pitch corrigido). No desempate, H1 vem primeiro, então **a demo de voz funcionar no palco é o ponto que mais pesa hoje** |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h, sem fork nem histórico importado | **RISCO** | O primeiro commit é de 22/11 01:22 −03, e os 391 commits vão de 22/11 a 30/11 23:09. O monorepo é de 30/11 e **importou** o histórico por `git subtree`, por orientação da organização (Discord, 30/11). Tenham o print à mão |
| X2 | Sem código privado anterior | precisa de humano | As datas batem. O README raiz declara o AvisAI de 21–22/11, depois da abertura, e `hfoletto/edi-proceda` aparece como referência no backend |
| X3 | Licença | OK | MIT na raiz e nas quatro pastas |
| X4 | Públicos até 15/12 | precisa de humano | O clone anônimo funcionou, então é público. A API do GitHub não estava acessível. Mantenham o monorepo **e** os separados públicos até 15/12 |
| X5 | Temas proibidos | OK | Nenhum |
| X6 | Sem dado pessoal real de terceiros na demo | OK com ressalva | As amostras do `check-rules` são fictícias: `+5519900000002` (`.env.example:43`, `settings.py:46`), `+5511900000001` com `carlos@rotasul.test` (`seed.py:36,105`), a mensagem de exemplo em `demo.py:144`, `+5511999999999` (`dispatch.ts`, `docs/RODAR-telas`) e um falso positivo em `rodar-logo.svg`. Ressalvas: na ligação ao vivo, usem o celular de quem **aceitou** atender (alguém do time ou um jurado que concordou), nunca o de um terceiro; a foto da família no pitch está fora da demo (ver *Alertas*) |
| X7 | Submissão completa até 30/11 23h59 | OK (presumido) | O time foi para a final, o que indica que a submissão foi aceita |
| X8 | Nenhum commit de 01/12 a 12/12 | OK até agora / **RISCO hoje** | Nenhum commit depois de 30/11 23:09:27 (`git log`, datas de autor e de commit). Qualquer commit hoje, sem autorização explícita da organização, é risco |
| X9 | Time de 1 a 4, **todos presentes na final** | **precisa de humano** | Os quatro precisam estar no local |
| X10 | Enquadramento | OK | Doca, estadia, aviso ao recebedor, OCOREN e central. O pitch abre com o pai caminhoneiro, mas a dor é logística (horas paradas e R$), não saúde. Mantenham assim: não puxem a história para cansaço ou segurança |

Resumo do `sh scripts/check-rules.sh` no monorepo (raiz e as quatro pastas): **0 FALHAS e 12 RISCOS.**
- X4, cinco vezes, uma por pasta: a API do GitHub não estava acessível, mas o clone anônimo funcionou.
- README: a raiz não tem seção de dependências, embora informe as versões de Node no "Rodar localmente". O keycloak não tem seção de dependências nem separação do que é de terceiros.
- X6: possíveis telefones na raiz, no backend, no web e no keycloak. Todos conferidos e fictícios, ou falso positivo.
- OK: X1 (primeiro commit em 22/11), licença, nenhum `.env` nem credencial versionados, main em dia com o remote, links de demo e vídeo e declaração do simulado em todos.

## Submissão

| # | Item | Status |
|---|---|---|
| S1 | Nome, frase e descrição | OK (presumido, finalista) |
| S2 | Trilha | OK (presumido) |
| S3 | Repositório | OK: monorepo `rodarglobal/rodar`, por orientação da organização |
| S4 | Demo HTTPS no ar | **OK** na Vercel às 11h28 (cinco rotas em 200). Backend e voz *precisam de humano* hoje |
| S5 | Vídeo de até 3 min | Encerrado: na final, o H4 é a apresentação |
| S6 | Aceite do regulamento | OK (presumido) |

## Maior retorno (hoje, sem commit)

1. **Provar a voz e o backend antes do palco e transformar o slide 7 em demo ao vivo.** Na rede do evento, com um roteador 4G de reserva, abram `/dashboard/mobile-demo` em aba anônima e cliquem em **Começar com voz**. Façam uma ligação real para um celular que aceitou atender e confiram `/health` (banco, LiveKit e SIP `true`). Se aparecer `voz_indisponivel`, recarreguem o crédito do LiveKit Inference ou da OpenAI. Se o teto do dia acabou, ajustem a variável na AWS. Nada disso é commit. Gravem uma tela de reserva dessa sessão real, para o caso de o Wi-Fi cair. No pitch, troquem o print por 60 a 90 s ao vivo: o motorista fala, o celular **na mão de um jurado** toca, o AvisAI pede doca e horário, e o painel mostra a espera virando R$ 525. **H1 6→7 = +1 (evita 6→5) e H4 6→7 = +1, ou seja, +2.**
2. **Corrigir os números do pitch para um júri de dados e economia (slides, sem commit).** (a) "326 testes" vira "841 testes automatizados", como no README, ou some, porque a demo ao vivo prova mais que o número. (b) No slide 2, digam de onde vêm os 14h ("a viagem do meu pai") e liguem isso aos 11h40 do IER. (c) No slide 4, os 91% ganham o recorte: "de 2.002 autônomos que esperam mais de 5 h". (d) No slide 8, troquem "R$ 100/mês vs R$ 146/h" por "**paga-se se evitar 41 minutos de espera por caminhão por mês**" (100 ÷ 146 ≈ 0,68 h) e digam em uma frase quem fica com os R$ 525: a transportadora cobra do embarcador ou do recebedor, com prova. (e) Traduzam o jargão: "R$ 2,50 por tonelada por hora", "as 5 primeiras horas são de graça", "central da transportadora". **Protege H3 em 8 (evita 8→7) e H4 +1 se as perguntas forem respondidas sem hesitar.**
3. **Fechar com o resultado, não com a URL, e ensaiar as perguntas difíceis.** O último slide deve trazer a conta e o pedido: "11h40 → R$ 525 com prova, por entrega; frota de 50 = R$ 113 mil/mês; próximo passo: piloto de 4 semanas com um recebedor" (é o "Começo rápido" do próprio site). A URL vai no rodapé. Ensaiem 5 respostas de 15 s: por que voz e não app; quem paga; o que acontece sem sinal (outbox offline); se a fala fica gravada (corrijam o README:42 em voz alta: o backend transcreve, mas não guarda a fala do recebedor em leitura aberta); por que o monorepo tem histórico importado (print do Discord). **H4 6→7 = +1, e é a base para chegar a 8 junto com o item 1.**

## Observações

- Os dois rodapés do pitch ("não é comprovante de cobrança" e "preço em validação") são honestos e ajudam a credibilidade com um júri de dados. Mantenham.
- Os relatos de espera de "até 10 dias" em Itu são extremos. Se aparecerem no pitch, digam "relato, não medição", como faz o site. Senão, um jurado cético usa isso para desconfiar dos números com fonte.
- O `PLAN.md` continua com *Demo path* vazio. O roteiro de 2 minutos da demo de hoje deveria estar escrito ali, ou no mínimo num papel com o celular de reserva já cadastrado. `rodar-ideas` não é repositório de código, então isto não é X8.
- O site aponta o código para o `rodar-web` separado. Isso não é eliminatório, porque o conteúdo é o mesmo e ele é público, mas pode gerar a pergunta "qual repositório foi entregue?". A resposta é o monorepo, com os separados como espelho.
- O `judge.yml` dentro das pastas dispara uma avaliação automática no `rodar-ideas`. Não é proibido e não expõe segredo (usa `secrets.IDEAS_DISPATCH_TOKEN`), mas se um jurado perguntar, digam que é uma checagem interna das regras.
- O regulamento não diz quanto tempo dura o pitch na final. Confirmem no local e cortem slides antes de cortar a demo.
- Depois de 15/12, os repositórios podem mudar de visibilidade. Até lá, não.

## Três notas (formato da plataforma)

Reavaliação independente do mesmo alvo: o monorepo `rodarglobal/rodar@de6a288`, o site público e os 9 slides, **lidos como documento, sem apresentação ao vivo**. A nota geral é a média simples das três.

| Item | Nota | Oficial | Diferença |
|---|---|---|---|
| Site no ar | **7,0** | 7,30 | −0,3 |
| Repositório | **8,0** | 9,00 | −1,0 |
| Slides do pitch | **5,0** | 4,14 | +0,9 |
| **Geral** | **6,7** | 6,81 | −0,1 |

### Site no ar: 7,0

O que mais tira ponto:
- A voz e o modo LIVE dependem do backend na AWS, que não foi verificado hoje (host bloqueado nesta sessão). Sem eles, a voz, o diferencial do produto, não aparece.
- A home é pesada em 3D e JavaScript, e o caminho até a demo tem várias portas (`/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web`, `/login`). O primeiro clique não é óbvio.
- O link de código aponta para o `rodar-web` separado, não para o monorepo submetido. O formulário de contato é MOCK, embora declarado.

O que mais sobe a nota:
- Garantir hoje que "Começar com voz" e a ligação funcionam na URL pública. Isso é configuração no provedor, não commit.
- Pôr um único botão "Ver a demo" logo na primeira tela.

**Onde discordo da oficial:** estou um pouco abaixo porque não consegui provar o backend e a voz. Concordo que o site funciona sem instalar nada e é transparente: os dados fictícios aparecem como "Exemplo · dados fictícios", o cálculo diz "não é comprovante de cobrança" e as fontes estão listadas.

### Repositório: 8,0

O que mais tira ponto:
- **A CI não roda no monorepo submetido.** Os workflows estão dentro das pastas e só rodam nos repositórios originais, então quem abre o `rodarglobal/rodar` não vê nenhum check verde.
- O `rodar-keycloak` é um "protótipo pendente", sem seção de dependências nem separação de terceiros no README, e o `check-rules` aponta 12 RISCOS. O `rodar-web/README.md:42` diz "nem transcrita", mas o backend transcreve.
- Há dívida visível: `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o estado da demo fica em memória e o histórico foi importado por subtree, o que gera o risco de X1 por "histórico importado".

O que mais sobe a nota (só depois do congelamento):
- Uma CI na raiz que chame os testes das quatro pastas.
- Corrigir o README:42 e completar o README do keycloak.

**Onde discordo da oficial:** o 9,0 premia o README raiz, que é excelente, e os 841 testes, que a contagem estática confere. Só que um 9 exige ser "referência de qualidade", e um monorepo sem CI ativa, com uma frase de privacidade errada e uma parte em protótipo, não chega lá.

### Slides do pitch (como documento): 5,0

O que mais tira ponto:
- **A demo é um print**, e o slide final é só a URL. Não há resultado, pedido nem próximo passo.
- **Os números não fecham para um leitor de dados:**
  - os "326 testes" contradizem os 841 do README;
  - os 14h do slide 2 não têm fonte;
  - os 91% aparecem sem o recorte;
  - "R$ 100/caminhão/mês vs R$ 146/h" compara unidades diferentes e usa uma base da NTC de 2016;
  - nenhum slide diz quem fica com os R$ 525.
- **Tem jargão sem tradução** (t·h, franquia, CCO, Lei 11.442). O slide da família, lido sem o apresentador, passa pouca informação.

O que mais sobe a nota:
- Um slide final com a conta e o pedido: R$ 525 por entrega, cerca de R$ 113 mil por mês numa frota de 50 e um piloto de 4 semanas.
- Corrigir os números: 841 testes, "paga-se com 41 min de espera evitada por caminhão por mês", a fonte dos 14h e o recorte dos 91%.

**Onde discordo da oficial:** fico 0,9 acima porque os slides têm o problema em uma frase, números com fonte nomeada (IER/SETCESP, CNTA, ANTT), o fluxo em 3 passos, um modelo de receita com preço e ressalvas honestas. Isso é mais do que "confuso" (3-4). Concordo que é a parte mais fraca da entrega e que **o meu H4 = 6 foi otimista**: ele presumia uma demo ao vivo, que os slides sozinhos não mostram.
