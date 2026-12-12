# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,91 / 10** (79,1%; Site 8,60 · Repositório 9,45 · Slides 5,69) às 12h35, com o site em `rodar-web@b3a313f`, o monorepo em `429afbf` e o **deck v2 (14 slides)** · último relatório: [`docs/report/final-20261212-1235.md`](docs/report/final-20261212-1235.md). **Essa simulação está velha:** o site agora está em `064bcda` (Heineken nomeada, 20 respostas de motoristas e TAM/SAM/SOM no FAQ), e o monorepo, em `a22bfba`, bate com ele (conferido por hash). **Antes de gastar um crédito, resolvam a prova da Heineken** e rodem `/judge final` de novo. Reenviem uma vez, **até 14h30**, só se a geral simulada passar de 6,81 + 0,3. Créditos: suponho 2 de 3 (confirmem no painel). A última avaliação conta mesmo se for pior. Depois dela, nenhum push.

**Nota do projeto: 28 / 40** (final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1330.md`](docs/report/judge-20261212-1330.md) · Antes: 28/40 às 13h13. Gatilho: `rodar-web@064bcda`. **Hoje, 12/12, é a final presencial**: o código pode mudar das 10h às 14h30. O monorepo enviado, [rodarglobal/rodar](https://github.com/rodarglobal/rodar), está em `a22bfba`, com os mesmos arquivos que estão no ar.

**Alertas:**
- **RISCO (fraude ou dado inflado):** "avaliados com a Heineken" e "14 dos 20 motoristas" não têm prova no repo. O git mostra, em 17 minutos, "opinião pessoal, não fala pela empresa" virar "citação autorizada por escrito" e 2 respostas virarem 20. Registrem a prova ou voltem ao texto de `30ef756` antes de enviar.
- **Contradição:** "dimensionamento avaliado pelo coordenador" contra "nenhuma resposta é apoio ou endosso" (`validacao-campo.md`). Troquem por "comentado".
- **X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Voz:** não foi testada desde 30/11. O `rodar-web/README.md:42` ainda diz "nem transcrita".
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e de lá para cá só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores) | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`064bcda`) | A afirmação sobre a Heineken sem prova no repo. Falta o tour com voz e ligação real na URL pública. O `README.md:42` contradiz o backend. O STATUS para no `5713b0f` | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e de lá para cá só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Resolver a Heineken antes de qualquer envio (10 min):** com a autorização por escrito, registrar na `validacao-campo.md` o cargo de quem autorizou, a data, o meio e quem guarda o original, o resumo das 20 respostas e quem aplicou o formulário, e trocar "avaliado" por "comentado". Sem a autorização, voltar ao texto de `30ef756` no web e no monorepo. (Protege H3 8, que pode cair a 6 ou 7, e evita a leitura de fraude.)
2. **Provar a voz agora:** em aba anônima, abrir `/dashboard/mobile-demo`, clicar em **Começar com voz** e fazer uma ligação real. Recarregar o crédito se aparecer `voz_indisponivel` e gravar uma tela de reserva. (H1 6→7 e H4 6→7: +2.)
3. **Rodar `/judge final` com o site e o monorepo do momento e o deck v2**, e reenviar uma vez até 14h30 só se a geral simulada passar de 6,81 + 0,3. Se for reenviar, corrigir no mesmo push o `rodar-web/README.md:42` ("nem transcrita") e conferir o monorepo por hash.
4. **No deck e no pitch:** usar os mesmos números do site (TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi, R$ 100 por caminhão por mês, 14 de 20) e fechar com o resultado (R$ 525 por entrega), dizendo "validação do problema, sem piloto". (H4 +1.)
5. **Garantir os quatro no local (X9)** e ter o print do Discord (X1). Até 15/12, nenhum repositório privado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
