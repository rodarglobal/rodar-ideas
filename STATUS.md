# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,91 / 10** (79,1%; Site 8,60 · Repositório 9,45 · Slides 5,69) às 12h35, com o site em `rodar-web@b3a313f`, o monorepo em `429afbf` e o **deck v2 (14 slides)** · último relatório: [`docs/report/final-20261212-1235.md`](docs/report/final-20261212-1235.md). **Essa simulação está velha:** o site agora está em `58262ce` ("premissas revisadas com a Heineken", sem "medido"), e o monorepo, em `5ae3a1f`, bate com ele (conferido por hash). Rodem `/judge final` agora e reenviem uma vez, **até 14h30**, só se a geral simulada passar de 6,81 + 0,3. Créditos: suponho 2 de 3 (confirmem no painel). A última avaliação conta mesmo se for pior. Depois dela, nenhum push.

**Nota do projeto: 28 / 40** (final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1357.md`](docs/report/judge-20261212-1357.md) · Antes: 28/40 às 13h37. Gatilho: `rodar-web@58262ce`. **Hoje, 12/12, é a final presencial**: o código pode mudar das 10h às 14h30. O monorepo enviado, [rodarglobal/rodar](https://github.com/rodarglobal/rodar), está em `5ae3a1f`, com os mesmos arquivos que estão no ar.

**Alertas:**
- **RISCO (fraude ou dado inflado), menor:** o "medido" saiu e a contradição com "não medições" fechou. A Heineken segue sem prova no repo, e o histórico público mostra quatro versões da afirmação em 45 min. Não mexam mais nesse texto, a não ser para registrar a prova.
- **Contradição de privacidade:** `validacao-campo.md:9` ("não citamos empresas nem cargo") contra a seção da linha 43 (Heineken, Itu, coordenador). Confiram também se o deck ainda diz "medido".
- **X9:** o `HACKATHON.md` registra 3 presentes de 4 credenciados. Falta a justificativa aceita da quarta pessoa.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Voz:** não foi testada desde 30/11. O `rodar-web/README.md:42` ainda diz "nem transcrita".
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e de lá para cá só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores) | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`58262ce`) | A Heineken está sem prova verificável, e a linha 9 contradiz a 43 em `validacao-campo.md`. Falta o tour com voz e ligação real na URL pública. O `README.md:42` contradiz o backend. O STATUS para no `5713b0f` | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e de lá para cá só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Rodar `/judge final` agora** com o site (`58262ce`), o monorepo (`5ae3a1f`) e o deck, e reenviar uma vez até 14h30 só se a geral simulada passar de 6,81 + 0,3. Depois do envio, nenhum push.
2. **Antes do envio, um último push de texto (5 min, web e monorepo no mesmo minuto), ou nenhum:** a linha 9 de `validacao-campo.md` passa a "Nas conversas de novembro…", "revisadas e avaliadas com" vira "revisadas com" e o `README.md:42` deixa de dizer "nem transcrita". No deck, nenhum "medido". (Evita −1 no V3 e protege o H3 8.)
3. **Provar a voz em aba anônima:** abrir `/dashboard/mobile-demo`, clicar em **Começar com voz** e fazer uma ligação real. Recarregar o crédito se aparecer `voz_indisponivel` e gravar uma tela de reserva para o palco. (H1 6→7 e H4 6→7: +2.)
4. **No deck e no pitch:** os mesmos números e palavras do site (TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi, R$ 100 por caminhão por mês, 14 de 20, "premissas revisadas", "estimativa"), fecho com o resultado (R$ 525 por entrega) e "validação do problema, sem piloto". (H4 +1.)
5. **Resolver o X9** (justificativa aceita da pessoa ausente, ou os quatro no local) e ter o print do Discord (X1). Até 15/12, nenhum repositório privado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
