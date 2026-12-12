# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md); as notas da [tentativa 2](docs/final/tentativa-2.md) ainda não foram registradas) · simulada **7,91 / 10** (79,1%; Site 8,60 · Repositório 9,45 · Slides 5,69) às 12h35, com o site em `rodar-web@b3a313f`, o monorepo em `429afbf` e o **deck v2 (14 slides)** · último relatório: [`docs/report/final-20261212-1235.md`](docs/report/final-20261212-1235.md). **Essa simulação está velha.** O site agora está em `65c091c`, com a carta de intenção da Tquiper no lugar de "sem piloto". O monorepo, em `8db16af`, bate com o site (conferido por hash). Rodem `/judge final` com o deck que vai ser enviado. Reenviem uma vez, **até 14h30**, só se a geral simulada passar de 6,81 + 0,3 e houver crédito. A última avaliação conta mesmo se for pior. Depois do envio, nenhum push.

**Nota do projeto: 28 / 40** (a final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1409.md`](docs/report/judge-20261212-1409.md) · Antes: 28/40 às 13h57. Gatilho: `rodar-web@65c091c`, às 14:07 −03, **depois das 10h de 12/12**, dentro da janela da final (X8 OK). O monorepo enviado, [rodarglobal/rodar](https://github.com/rodarglobal/rodar), está em `8db16af`, com os mesmos arquivos que estão no ar.

**Alertas:**
- **RISCO, dado sem prova:** a carta de intenção da Tquiper (piloto de 4 semanas com 5 veículos) não tem dia, anexo, metas nem autorização de citação em `evidence/validacao-campo.md:32`. A Heineken também segue sem prova. Registrem a prova ou tirem a afirmação.
- **Contradição nova:** `validacao-campo.md:44` diz "Nenhum deles é cliente, parceiro ou piloto" e "não citamos… a transportadora", e a linha 32 lista a Tquiper com piloto assinado. "Quatro pontos da cadeia" (linha 3 e `home.ts:178`) não conta a Tquiper, e a linha 9 ("não citamos as empresas") segue em conflito com o resto do arquivo.
- **Deck × site:** se o deck ainda diz "sem piloto", contradiz o site (−1 no V3). Se cita a carta, o C7 sobe. A Tquiper (5 veículos, locação de equipamentos) está fora do perfil de frota de 40 a 50 caminhões: tenham a resposta pronta.
- **X9:** o `HACKATHON.md` registra 3 presentes de 4 credenciados. Falta a justificativa aceita da quarta pessoa.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Voz:** não foi testada desde 30/11. O `rodar-web/README.md:42` ainda diz "nem transcrita".

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e desde então só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores) | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`65c091c`) | A carta da Tquiper e a Heineken não têm prova. A linha 44 contradiz a 32 em `validacao-campo.md`, e "quatro pontos" está errado. O `README.md:42` contradiz o backend. O STATUS parou no `5713b0f` | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e desde então só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Fechar a prova da carta ou tirá-la, com um só push no web e no monorepo, até 14h30.** Registrem o dia, o escopo, a data de início e a autorização da Tquiper em `validacao-campo.md:32`. Na linha 44, "nenhum deles é piloto" vira "nenhum deles é cliente pagante; a Tquiper assinou carta de piloto". "Quatro" vira "cinco" (pt e en). Isso protege o H3 8 e evita −1 no V3. Se não der tempo de fazer o push e reenviar, não mexam.
2. **Rodar `/judge final`** com o site (`65c091c`), o monorepo (`8db16af`) e o deck que vai ser enviado. Reenviem uma vez até 14h30 só se a geral simulada passar de 6,81 + 0,3. Depois do envio, nenhum push.
3. **Provar a voz em aba anônima** (`/dashboard/mobile-demo` › **Começar com voz**, mais uma ligação real). Se aparecer `voz_indisponivel`, recarreguem o crédito e gravem uma tela de reserva para o palco. (H1 6→7 e H4 6→7: +2.)
4. **No deck e no pitch, as mesmas palavras do site:** carta de intenção, piloto ainda não começou, sem cliente pagante, premissas revisadas e estimativa. Os mesmos números também: TAM R$ 2,04 bi, SAM R$ 121,4 mi, SOM R$ 1,2 mi, R$ 100 por caminhão por mês e 14 de 20. Fechem com o resultado (R$ 525 por entrega) e tenham pronta a resposta sobre o perfil da Tquiper. (H4 +1.)
5. **Resolver o X9** (justificativa aceita da pessoa ausente, ou os quatro no local) e ter o print do Discord para o X1. Até 15/12, nenhum repositório privado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
