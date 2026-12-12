# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,91 / 10** (79,1%; Site 8,60 · Repositório 9,45 · Slides 5,69) às 12h35, com o site em `rodar-web@b3a313f`, o monorepo em `429afbf` e o **deck v2 (14 slides)** · último relatório: [`docs/report/final-20261212-1235.md`](docs/report/final-20261212-1235.md). **Essa simulação está velha:** o site agora está em `30ef756` (fallback visível, robôs de IA pelo nome no `robots.txt`, HTML e H1 próprios por tela e prova social de campo ampliada), e o monorepo, em `91b3eb7`, bate com ele. Rodem `/judge final` de novo e reenviem uma vez, **até 14h30**, só se a geral simulada passar de 6,81 + 0,3. Créditos: suponho 2 de 3 (confirmem no painel). A última avaliação conta mesmo se for pior. Depois dela, nenhum push.

**Nota do projeto: 28 / 40** (final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1313.md`](docs/report/judge-20261212-1313.md) · Antes: 28/40 às 12h25. Gatilho: `rodar-web@30ef756`. **Hoje, 12/12, é a final presencial**: o código pode mudar das 10h às 14h30. O monorepo enviado, [rodarglobal/rodar](https://github.com/rodarglobal/rodar), está em `91b3eb7`, com os mesmos arquivos que estão no ar (conferido por hash).

**Alertas:**
- **X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Voz:** o backend está no ar (`/health` ok às 13h14), mas a voz não foi testada desde 30/11. O `rodar-web/README.md:42` ainda diz "nem transcrita".
- **Fallback visível:** até o React montar, o texto puro aparece sem estilo. Confiram no celular com 4G lento.
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e de lá para cá só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores). O `/health` está ok | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`30ef756`) | Falta o tour com voz e ligação real na URL pública. O `README.md:42` contradiz o backend. O STATUS para no `5713b0f` | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e de lá para cá só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Provar a voz agora:** em aba anônima, abrir `/dashboard/mobile-demo`, clicar em **Começar com voz** e fazer uma ligação real. Recarregar o crédito se aparecer `voz_indisponivel` e gravar uma tela de reserva. (H1 6→7 e H4 6→7: +2.)
2. **Rodar `/judge final` com `30ef756`, `91b3eb7` e o deck v2**, e reenviar uma vez até 14h30 só se a geral simulada passar de 6,81 + 0,3. O último envio é o que conta.
3. **Se for reenviar,** corrigir o `rodar-web/README.md:42` ("nem transcrita") e levar ao monorepo no mesmo minuto, conferindo por hash. Se não for reenviar, nenhum push.
4. **No pitch:** fechar com o resultado (R$ 525 por entrega, piloto de 4 semanas), usar o mesmo preço do site (R$ 100 por caminhão por mês) e citar a validação nova (indústria e SETCESP) como validação do problema, sem piloto. (H4 +1.)
5. **Garantir os quatro no local (X9)** e ter o print do Discord (X1). Até 15/12, nenhum repositório privado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
