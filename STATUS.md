# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,90 / 10** (79,0%; Site 8,55 · Repositório 9,45 · Slides 5,69) às 12h03, com o **deck v2 (14 slides)** e o e-mail `@rodar.com`. Com o gmail de volta (`5713b0f`), contem uns −0,02 (cerca de 7,88) · último relatório final: [`docs/report/final-20261212-1203.md`](docs/report/final-20261212-1203.md). **Reenviem uma vez, até ~13h15**, com o deck v2 em PDF já ajustado ("negociar" no lugar de "cobrar", R$ 2.102, 841 testes, "3 no ar", "Sim, por OCOREN" e um pedido no fecho). O site no ar (`rodar-web@5713b0f`) e o monorepo (`rodarglobal/rodar@9f6d557`) batem. Créditos: suponho 2 de 3 (confirmem no painel). A última avaliação conta mesmo se for pior; depois dela, nenhum push.

**Nota do projeto: 28 / 40** (final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1225.md`](docs/report/judge-20261212-1225.md) · Antes: 27/40. O H1 volta de 5 para 6 com o contato corrigido. **Hoje, 12/12, é a final presencial**: o código pode mudar até 14h30 (meta 14h00).

**Alertas:**
- **X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final, ou com justificativa aceita.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Voz:** o backend está no ar (`/health` ok às 12h25), mas a voz não foi testada desde 30/11.
- **README:** o `rodar-web/README.md:42` ainda diz "nem transcrita", e o backend transcreve no canal `fala_demo`.
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site, e o monorepo precisa do mesmo commit antes de qualquer reenvio.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e de lá para cá só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores). O `/health` está ok e roda o código do HEAD | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`5713b0f`; antes 15) | O contato voltou ao gmail, que recebe mensagens, e já está no monorepo. Falta o README:42. O STATUS do repo ainda fala em "domínio próprio" | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e de lá para cá só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Provar a voz agora:** em aba anônima, abrir `/dashboard/mobile-demo`, clicar em **Começar com voz** e fazer uma ligação real. Recarregar o crédito se aparecer `voz_indisponivel` e gravar uma tela de reserva para o palco. (H1 6→7 e H4 6→7: +2.)
2. **Rodar `/judge final` com o deck v2 ajustado e reenviar uma vez até ~13h15**, só se a geral simulada passar de 6,81 + 0,3. O último envio é o que conta. Depois dele, nenhum push.
3. **Só se for reenviar:** corrigir o `rodar-web/README.md:42` ("nem transcrita"), levar ao monorepo no mesmo minuto e conferir que site e monorepo batem antes de enviar. (5 min.)
4. **No pitch:** fechar com o resultado (R$ 525 por entrega, piloto de 4 semanas) e um pedido, usar o mesmo preço do site (R$ 100 por caminhão por mês) e ter pronta a resposta sobre R$ 146/h (deck) × R$ 226,95/h (site). (H4 +1.)
5. **Garantir os quatro no local (X9)** e ter o print do Discord (X1). Até 15/12, nenhum repositório privado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
