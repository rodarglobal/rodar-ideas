# Judge: rodar-web, 2026-11-29 23:45

Gatilho: push na main de rodar-web 27b37b4 por HenryFacens. Commit avaliado: 27b37b4.

**Nota do repo: 16 / 20** (H1+H2)

Desde o score de `7432537` (16/20, 29/11 23:23) entrou um commit, `27b37b4` ("feat(home): relatos de campo de Sorocaba e Itu como evidência de impacto"), com 8 arquivos e +149/−6 linhas:

- `evidence/validacao-campo.md` (novo): conversas informais com pessoas de dois recebedores de alimentos, um supermercado em Sorocaba (espera de até 2 dias) e uma distribuidora em Itu (até 10 dias). O registro não cita empresas nem pessoas e declara os limites: relatos, sem medição, amostra de conveniência e nenhum piloto.
- Home: nova seção **Em campo** (`#campo`, componente `HomeField`), entre a calculadora e "Como funciona", em pt-BR e en. A estadia de cada relato sai de `fieldReportStay` → `stayValue`, a mesma regra da Demo. Conferi a conta: 48 h com carreta de 30 t dá 43 × 30 × R$ 2,50 = R$ 3.225, e 240 h dá R$ 17.625. Bate com o texto do `evidence/`.
- README: um bullet novo em "Por que importa", o link em "Ver sem instalar nada" e a seção "O que é simulado" atualizada.

É conteúdo e apresentação. Não muda o fluxo da demo, as rotas nem a integração com o backend. Por isso H1 e H2 ficam onde estavam. O ganho deste commit vai para o **H3 do projeto**, que não se pontua aqui.

Não rodei `npm ci` nem os testes neste ciclo: o checkout da CI não tem `node_modules`, e o diff é um componente de apresentação com uma função de uma linha. O último run local completo (`033c898`) deu 171/171 testes, e typecheck, lint e build passaram. `fieldReportStay` e `HomeField` não têm teste novo.

Saída de `sh scripts/check-rules.sh ../rodar-web`: **0 FALHA e 2 RISCOS**.

- X1, X3 (MIT) e X4 (público, não é fork): OK. Primeiro commit em 22/11/2026.
- S4 e S5: o README tem execução, dependências, demo HTTPS, o que é simulado e os terceiros. **RISCO:** falta o link do vídeo de até 3 min.
- X6: nenhum `.env` nem credencial. **RISCO** de possíveis CPF ou telefone em `docs/RODAR-telas/.../04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São placeholders (`+5511999999999` em texto de validação E.164).
- X7 e X8: a main está em dia com o remote. Falta 1d0h para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo), com cerca de 24h de prazo:** `README.md:40` ainda é o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. É o único entregável que falta neste repo, e ele vale para o projeto inteiro (S5/X7). O `tour.mp4` de 1 min não substitui o vídeo.
- **Push às 23:45 de 29/11, com mudança visível na home.** A seção nova muda a página que o vídeo vai mostrar. Grave o vídeo sobre um commit com CI verde e, depois de gravar, congele `/home`, `/demo` e `MobileWebDemoPage`.
- **Pendente de ciclos anteriores (H1):** o link "Demo do app mobile" do menu (`HomeNav.tsx:36`) continua indo para `/dashboard/mobile-demo`, que passa por `/login` sem sessão. O rodapé continua em `/mobile-web`. Também falta conferir o tour com ligação real na URL pública depois de `e1a39f7`.
- **Exagero na seção nova:** o título do terceiro cartão, "A causa é a falta de aviso.", afirma como fato o que o `evidence/` chama de "Na nossa leitura". Os entrevistados falaram em "falta de planejamento antecipado da chegada". Um jurado de dados vai notar o salto. Afeta o H3 do projeto, não a nota deste repo.
- **STATUS desatualizado:** o `repos/rodar-web/STATUS.md` ainda tem como commit verificado `033c898`. Ele dá o link do menu como "Não commitado", mas a mudança já está em `7432537`, e não cita `0ef62bf` nem `27b37b4`. A contagem de testes também está velha: o STATUS diz 146 e o README (linha 35) diz 156, mas são 171. Nada marcado como **Ok** falta no código. Quem corrige é o time, com `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | A demo pública segue no ar e o botão "Ver a demo" (`/demo`) continua entrando sem login. A seção "Em campo" é estática e calcula a estadia com a mesma `stayValue` da Demo, então não acrescenta caminho que possa quebrar. Não sobe a 9 por três motivos: falta o vídeo de 3 min, falta prova de vários tours com ligação real na URL pública, e o link do menu ainda passa por `/login`. |
| H2 | Implementação técnica | 8 | O commit segue o padrão do repo: os dados ficam em `model.ts` (`HOME_FIELD_REPORTS`), os textos no i18n em pt-BR e en, a regra de negócio não é duplicada (usa `stayValue`), o HTML é acessível (`aria-labelledby`, `home-sr-only`) e os limites estão declarados no README. O resto continua valendo: contrato de `/cco/estado` testado, CI com lint, typecheck, testes, build e e2e, e LiveKit, SSE e Google Routes bem usados. Não chega a 9 por quatro motivos: `MobileWebDemoPage.tsx` tem cerca de 1.230 linhas, faltam testes do 503 e de `fieldReportStay`, a contagem de testes no README está defasada, e a mesma demo tem dois links que levam a rotas diferentes. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. Os relatos de campo são o primeiro contato com recebedores reais, ainda sem medição. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **16/20** | Igual ao anterior (`7432537`). |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK | O README declara a origem no UNMUTE by Agora, de 21 e 22/11, nos mesmos repos |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os relatos de campo não citam empresa, pessoa nem cargo. Os achados do script são placeholders. Um celular com cara de real que foi removido em `0ef62bf` segue no histórico do git, fora da demo |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | A seção "O que é simulado" agora também descreve a seção "Em campo" e a origem dos números dela |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e o SIP do backend |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home` e `/demo` |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente (linha 40) |

## Maior retorno

1. **Gravar o vídeo de até 3 min e pôr o link na linha 40 do README.** Abra com o caminhão parado na doca: "11h40 em média, e até 10 dias no pior caso que ouvimos em Itu". Entre por `/demo`, mostre a ligação real e termine com a estadia em R$. Isso fecha o RISCO S5. **H1 8→9 = +1**, e é o que mais pesa no H4 do projeto.
2. **Voltar o link "Demo do app mobile" do menu para `/mobile-web`, ou passá-lo pelo `DEMO_ENTRY`.** É uma linha e tem que ir antes de gravar. **Evita H1 8→7 (−1)** se o jurado clicar no menu e parar no login.
3. **Fazer 3 tours completos com ligação real na URL pública e registrar o resultado com `/registrar`.** Na mesma passada, trocar o título "A causa é a falta de aviso." por algo fiel ao relato, como "A causa: ninguém sabe quando o caminhão chega". **Evita H1 8→7 (−1)** e protege o H3 do projeto de um jurado cético.

## Observações

- Os relatos ("até 10 dias", "todos disseram que faz sentido") são o tipo de evidência que o júri de dados e de produto lê com desconfiança. O `evidence/` é honesto sobre isso. A nota alta em H3 só vem com o próximo passo que o próprio documento propõe: uma rota medida antes e depois.
- O autor do commit usa o e-mail de um domínio corporativo. Isso não afeta nenhuma regra, mas vale confirmar que nada do trabalho ou dos relatos vem de material interno não público de um empregador (X2 trata de código, não de conversas).
- O caminho do repo que chegou na tarefa (`/home/runner/work/rodar-web`) não existe. Avaliei o checkout que está em `/home/runner/work/rodar-ideas/rodar-web`, no HEAD `27b37b4`.
- A partir de 01/12 e até 12/12, nenhum commit neste repo (X8).
