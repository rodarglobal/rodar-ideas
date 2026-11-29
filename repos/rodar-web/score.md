# Judge: rodar-web, 2026-11-29 00:24

Gatilho: push na main de rodar-web 8f687f7 por lucaslco1. Commit avaliado: 8f687f7.

**Nota do repo: 15 / 20** (H1+H2)

Desde o score de `7421afa` (15/20, 28/11 20:55) entraram 3 commits (`4a5db7b`, `a850ed5` e o merge `8f687f7`), 21 arquivos, +285/−76. Todos mexem só na home e no README:

- `4a5db7b` feat(home): seção **Fontes** (`#fontes`, `HomeSources`) com 6 documentos públicos linkados: IER 2025/SETCESP, Lei 11.442, ANTT, CNTA, NTC e STF. A lista fica em `HOME_SOURCES` (`model.ts`), e a primeira tela e o menu levam a ela. A história 3D agora conta a viagem em 5 frases (saída, aviso ao recebedor, doca, central, registro). A tela de carregamento caiu de 1,8 s/8 s para 0,6 s/2,5 s. Os cartões de "por onde começar" listam o que entra no plano, e a calculadora deixou de prometer que "a frota recupera" dinheiro. São 3 testes unitários novos e mais um passo no smoke e2e (6 links em `#fontes`).
- `a850ed5` docs(readme): capturas e legendas novas. A seção "O que é simulado" agora cita `HOME_SOURCES`.
- Isso fecha a lacuna do `STATUS.md` ("11h40 no título sem citar a fonte"). É ganho de H3 e H4 do projeto, não deste repo.

Rodei localmente em `8f687f7`, depois de `npm ci`. `typecheck` não deu erros. `lint` checou 177 arquivos sem aviso. `npm test` passou **163/163** (eram 160). `build` passou, com o aviso de chunk acima de 500 kB de sempre. Não rodei o e2e (o runner não tem Chromium). Em `rodar-web-beta.vercel.app`, `/`, `/home`, `/demo` e `/dashboard/mobile-demo` respondem 200, e o bundle publicado já tem a seção de fontes (`setcesp.org.br`), ou seja, o deploy está em dia.

`sh scripts/check-rules.sh ../rodar-web`: **0 FALHA, 2 RISCOS**. São o S5 (README sem o link do vídeo de até 3 min) e o X6 (possíveis CPF e telefone, que são placeholders). X1, X3, X4 e X7/X8 estão OK. Faltam 1d23h para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo), faltando menos de 48h:** `README.md:39` ainda é `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O `tour.mp4` de 1 min 9 s (linhas 23 e 33) não substitui o vídeo de submissão. É o único item de submissão pendente neste repo e pesa no projeto inteiro (S5/X7).
- **A ligação real ("Receba a ligação do agente") continua exposta na demo pública sem trunk SIP na AWS** (segundo o `STATUS.md` do time). O front trata o 503, mas um jurado que digita o próprio número e não recebe nada tira ponto de H1. Nada mudou neste ciclo.
- **O README ainda se contradiz sobre voz e telefonia (segundo score seguido).** A linha 313 diz "sem áudio, SIP ou chamada telefônica", contra a ligação real e o tour por voz. As linhas 184 e 281 dizem "Agora RTC", mas o operador usa LiveKit desde `e284908`. O commit `a850ed5` mexeu no README e não corrigiu isso. A declaração do que é simulado é a que as regras exigem.
- **O cache negativo da Routes API segue aberto (quarto score seguido):** `src/features/fleet/components/FleetMap.tsx:123`, `.catch(() => { mapRes.snapping.delete(trip.id); })`. Só afeta o modo API.
- **O teste de contrato de `/cco/estado` (motivos `aproximacao`, `cco_sem_resposta`, `atraso` passando por `isCall`/`projectSnapshot`) não existe.**
- **X6 (registro):** `docs/RODAR-telas/.../04-trip-dispatch-cadastro/index.html:79` (CPF zerado) e `src/assets/locales/dispatch.ts:62,216,292,446` (`+5511999999999` em texto de validação) são placeholders: **OK**.
- **STATUS desatualizado:** o `STATUS.md` do time para em `7421afa`. Não cita `4a5db7b`/`a850ed5` (fontes, loader mais curto). O item 3 do resumo ainda diz que a home cita o 11h40 "sem citar a fonte", o que deixou de ser verdade. Nada marcado **Ok** falta no código. Cabe ao time rodar `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | A demo pública está no ar e no commit atual. A home explica a doca em uma frase e agora prova o número. "Ver a demo" entra sem login. Typecheck, lint, 163 testes e build passam. O loader mais curto ajuda o jurado com pressa. Não sobe a 9: o vídeo de 3 min não existe, a ligação real na URL pública depende de um trunk SIP não configurado, e a voz/ligação real seguem como "não conferido" pelo próprio time. |
| H2 | Implementação técnica | 7 | As mudanças são limpas: dados das fontes separados do texto (i18n pt-BR/en), tipos derivados de `as const`, teste que garante as duas línguas e o link HTTPS, e e2e que conta os links. Não passa de 7 pelos mesmos motivos do score anterior, nenhum tocado neste ciclo: contrato de `/cco/estado`, cache negativo da Routes API, `MobileWebDemoPage.tsx` grande e README com declarações desatualizadas. Os testes que fazem regex sobre o código-fonte (`home.test.mjs`) são frágeis, mas aceitáveis para um hackathon. |
| H3 | Impacto | avaliado no projeto | Sem nota. A seção Fontes, com 6 documentos públicos brasileiros linkados, é exatamente a "evidência brasileira" da faixa 7-8 da rubrica, e fica visível para um júri sem ninguém de logística. |
| H4 | Comunicação | avaliado no projeto | Sem nota. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **15/20** | Igual ao anterior. O ciclo melhorou o impacto e a comunicação do produto, mas não fechou nenhum alerta de H1/H2 deste repo. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK | O README declara a origem no UNMUTE by Agora (21 e 22/11, mesmos repos) |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork (check-rules) |
| X6 | Sem dado pessoal real | OK | Placeholders. A ligação real usa só o número do próprio visitante, com aceite e mascarado |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK, com ressalva | A seção "O que é simulado" existe e cita as fontes, mas a linha 313 ("sem SIP ou chamada telefônica") está desatualizada |
| — | Terceiros declarados | OK, com ressalva | Google Maps, Routes API, OSRM/OSM e LiveKit estão declarados. As linhas 184 e 281 ainda citam Agora RTC |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home` e `/demo`, no ar e no commit atual |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente (linha 39) |

## Maior retorno

1. **Gravar o vídeo de até 3 min e pôr o link no README, no lugar da linha 39.** Comece pela frase da home ("Seu caminhão ficou 11h40 na doca..."), mostre um segundo da seção Fontes como prova, entre em `/demo`, mostre a voz comandando o celular e o aviso ao recebedor, e termine com a estadia calculada. Fecha o RISCO S5. **H1 8→9 = +1**, e é o que mais pesa no H4 do projeto.
2. **Deixar a ligação real à prova do júri e corrigir o README no mesmo commit.** Configure e teste o trunk SIP na AWS, ou esconda o cartão quando `/demo/ligar` devolver 503. Corrija as linhas 184, 281 e 313 (LiveKit; a ligação real como opção do modo com backend). **Evita H1 8→7 (−1)** e tira a contradição na declaração do que é simulado.
3. **Teste de contrato de `/cco/estado` e cache negativo em `FleetMap.tsx:123`** (`mapRes.snapped.set(trip.id, base)` no `catch`). **H2 7→8 = +1.**

## Observações

- O tema deste ciclo, mostrar a fonte de cada número, foi a escolha certa para um júri de dados, produto e economia. Não mexa mais na home: ela já serve para a abertura do vídeo.
- O merge `8f687f7` usou merge commit (sem squash), o que está certo. A mensagem `merge: ...` não segue o formato convencional, mas isso não afeta a nota.
- O último push foi às 00:24 de 29/11. Daqui até 30/11 23h59, cada push na home ou na demo é risco de quebrar o que o vídeo vai mostrar. Grave o vídeo sobre um commit com a CI verde conferida no Actions e congele `/home`, `/demo` e `MobileWebDemoPage` depois disso.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8).
