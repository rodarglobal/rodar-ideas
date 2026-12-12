# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,26 / 10** (72,6%; Site 8,40 · Repositório 9,25 · Slides 4,14) às 11h40, com o site em `b0fd5f4` · último relatório: [`docs/report/final-20261212-1140.md`](docs/report/final-20261212-1140.md). Reenviar **uma vez**, até as 14h00, com o **deck v2 em PDF** (simulada ~7,9). Créditos: suponho 2 de 3 (confirmem no painel). Desde as 10h o código pode mudar (HACKATHON.md › Final presencial).

**Nota do projeto: 28 / 40** (final exige 20; a final zera a fase online) · último relatório: [`docs/report/judge-20261212-1140.md`](docs/report/judge-20261212-1140.md) · **hoje, 12/12, é a final presencial**. O código pode mudar das 10h às 14h30, e o monorepo enviado, [rodarglobal/rodar](https://github.com/rodarglobal/rodar), está em `b0fd5f4`, sincronizado com os commits de hoje. Nota virtual real, tentativa 1: **6,81** (7,30 · 9,00 · 4,14).

**Alertas:**
- **X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final.
- **X1 (RISCO):** o monorepo tem histórico importado por subtree, por orientação da organização. Levem o print do Discord.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12.
- **Depois do último envio, nenhum push:** cada push no `rodar-web` publica outro site, e o link ao vivo tem de bater com o código avaliado.
- **Voz:** o backend está no ar (`/health` 200 às 11h4x), mas a voz não foi testada desde 30/11. O sitemap lista rotas que canonizam para `/home`, e o `rodar-web/README.md:42` ainda diz "nem transcrita".

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`c970cbd`; o score é de `cf667a3`, e de lá para cá só mudaram o README e o `.idea`) | A voz não foi provada desde 30/11 (crédito dos provedores). O `/health` está ok | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`aa1bf7b`) | O SEO novo está no ar. Faltam o sitemap e a canonical por rota, um contato em domínio próprio e a correção do README:42 | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`10e2dfa`; o score é de `647743f`, e de lá para cá só mudaram o link do vídeo e o `.idea`/`.pyc`) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | É um protótipo fora da demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Provar a voz agora:** testar **Começar com voz** e uma ligação real em `/dashboard/mobile-demo`, numa aba anônima. Recarregar o crédito se aparecer `voz_indisponivel`, gravar uma tela de reserva e levar a demo ao vivo para o palco. (H1 6→7 e H4 6→7: +2.)
2. **Antes de reenviar:** deixar no `sitemap.xml` só `/home` (ou gerar a canonical por rota), corrigir o README:42, sincronizar o monorepo e então rodar `/judge final` com o deck v2. Reenviem só se a geral simulada passar de 6,81 + 0,3. O último envio é o que conta, mesmo se for pior.
3. **No pitch:** fechar com o resultado (R$ 525 por entrega, R$ 113 mil por mês numa frota de 50, piloto de 4 semanas), dar o recorte dos 91% e dizer quem fica com os R$ 525. Usar o mesmo preço do site (R$ 100 por caminhão por mês). (H4 +1.)
4. **Garantir os quatro no local (X9)** e ter o print do Discord sobre o monorepo (X1) no celular.
5. Até 15/12, nenhum repositório privado, arquivado ou apagado (X4). Depois da final, rodar `/registrar` para web, backend e mobile.
