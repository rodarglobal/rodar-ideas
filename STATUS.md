# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,91 / 10** (79,1%; Site 8,60 · Repositório 9,45 · Slides 5,69) às 12h35, com o site em `rodar-web@b3a313f`, o monorepo em `429afbf` e o **deck v2 (14 slides)** · último relatório: [`docs/report/final-20261212-1235.md`](docs/report/final-20261212-1235.md) (antes: 7,90 às 12h03 e 7,26 às 11h40). Nenhuma regressão. O risco do contato `@rodar.com` foi resolvido (o site voltou ao e-mail do Henry, com a explicação, e está igual no monorepo): os alertas de contato abaixo são do judge projeto das 11h59. **Reenviem uma vez, até ~13h15**, com o deck v2 em PDF. Antes, se der, façam 20 min de texto no deck: "negociar" no lugar de "cobrar" (slides 9 e 11), 841 testes, R$ 2.102, "3 no ar", um pedido no fecho e o título do slide 9 sem espaçamento entre letras. Créditos: suponho 2 de 3 (confirmem no painel). A última avaliação conta mesmo se for pior; depois dela, nenhum push.

**Nota do projeto: 27 / 40** (final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1159.md`](docs/report/judge-20261212-1159.md) · Antes: 28/40, e o H1 cai de 6 para 5 pela regressão do contato. **Hoje, 12/12, é a final presencial**: o código pode mudar das 10h às 14h30. O monorepo enviado, [rodarglobal/rodar](https://github.com/rodarglobal/rodar), está em `b0fd5f4` e **não tem o `bbcdbe5`** que já está no ar.

**Alertas:**
- **REGRESSÃO, contato:** o site usa `contatorodar.global@rodar.com`, mas o `rodar.com` não tem MX e está à venda (302 para a HugeDomains). O e-mail volta para quem escreve, e "domínio próprio" não é verdade. Voltem ao gmail ou registrem um domínio com MX hoje.
- **Aderência (V2):** o site no ar tem o `bbcdbe5` (contato novo e sitemap com 2 URLs). O monorepo tem o gmail e o sitemap com 5 URLs. Sincronizem antes de reenviar, ou revertam o site.
- **X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Voz:** o backend está no ar, mas a voz não foi testada desde 30/11. O `rodar-web/README.md:42` ainda diz "nem transcrita".
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e de lá para cá só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores). O `/health` está ok | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (`bbcdbe5`; antes 16) | O contato aponta para um domínio sem MX (`rodar.com`, à venda). O sitemap foi corrigido. Faltam o README:42 e o envio ao monorepo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e de lá para cá só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Corrigir o contato** (gmail do time ou domínio com MX) nos 5 lugares e no e2e, e o `README.md:42` no mesmo commit. São 10 min. (H1 5→6: +1, e a regressão do V1 sai.)
2. **Provar a voz agora:** em aba anônima, abrir `/dashboard/mobile-demo`, clicar em **Começar com voz** e fazer uma ligação real. Recarregar o crédito se aparecer `voz_indisponivel` e gravar uma tela de reserva. (H1 6→7 e H4 6→7: +2.)
3. **Sincronizar o monorepo com o web corrigido**, rodar `/judge final` com o deck v2 e reenviar só se a geral simulada passar de 6,81 + 0,3. O último envio é o que conta. Depois dele, nenhum push.
4. **No pitch:** fechar com o resultado (R$ 525 por entrega, piloto de 4 semanas), usar o mesmo preço do site (R$ 100 por caminhão por mês) e não falar em "domínio próprio". (H4 +1.)
5. **Garantir os quatro no local (X9)** e ter o print do Discord (X1). Até 15/12, nenhum repositório privado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
