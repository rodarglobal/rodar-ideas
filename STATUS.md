# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Final 12/12, jurados virtuais:** real **6,81 / 10** (68,1%; Site 7,30 · Repositório 9,00 · Slides 4,14, [tentativa 1](docs/final/tentativa-1.md)) · simulada **7,26 / 10** (72,6%; Site 8,40 · Repositório 9,25 · Slides 4,14) às 11h40, com o site em `b0fd5f4` · último relatório: [`docs/report/final-20261212-1140.md`](docs/report/final-20261212-1140.md). Reenviar **uma vez**, até as 14h00, com o **deck v2 em PDF** (simulada ~7,9). Créditos: suponho 2 de 3 (confirmem no painel). Desde as 10h o código pode mudar (HACKATHON.md › Final presencial).

**Nota do projeto (fase online): 28 / 40** (a final zera a fase online) · último relatório de projeto: [`docs/report/judge-20261212-1126.md`](docs/report/judge-20261212-1126.md). A submissão online (monorepo [rodarglobal/rodar](https://github.com/rodarglobal/rodar) `de6a288`, 30/11 23h09) está fechada.

**Alertas:**
- **X9:** os quatro (Jeferson, Henry, Lucas e Eduardo) têm de estar presentes na final. Uma falta só vale com justificativa aceita.
- **X8:** nenhum commit nem push hoje em nenhum repositório de código, nem no monorepo nem nos separados, sem autorização **explícita** da organização.
- **X1 (RISCO):** o monorepo importou o histórico com `git subtree`, e a regra 6.1 cita "histórico importado". Foi orientação da organização (Discord, 30/11). Levem o print da mensagem.
- **X4:** o monorepo e os quatro repositórios separados ficam públicos até 15/12, porque o site aponta para o `rodar-web` separado.
- **Pitch:** o slide 7 diz "326 testes", e o README raiz diz 841. O 326 deixa o backend de fora. A voz e o backend não foram provados desde 30/11: testem antes de subir ao palco.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`cf667a3`; no monorepo, `d931156`, só muda o README) | O `/health` e a voz não foram verificados hoje (host bloqueado nesta sessão), e o crédito dos provedores tinha acabado em 30/11 | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`559ca8a`, no monorepo) | Está no ar (cinco rotas em 200 às 11h28). A voz e o modo LIVE dependem do backend. O README:42 ainda diz "nem transcrita" | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`647743f`; no monorepo, `cfc85a8`, só muda o link do vídeo) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, `b9b5639`) | Está no monorepo como "protótipo pendente" e não se liga à demo. O README não tem dependências nem separação de terceiros | [repo](https://github.com/rodarglobal/rodar-keycloak) · [no monorepo](https://github.com/rodarglobal/rodar/tree/main/rodar-keycloak) |

## Falta para o projeto inteiro

1. **Antes do palco, sem commit:** testar **Começar com voz** e uma ligação real em `/dashboard/mobile-demo`, na rede do evento e com 4G de reserva, e conferir o `/health`. Se faltar crédito ou o teto de ligações tiver acabado, recarregar ou ajustar no provedor ou na AWS. Gravar uma tela de reserva. No pitch, trocar o print do slide 7 por 60 a 90 s ao vivo, com o celular de um jurado tocando. (H1 6→7 e H4 6→7: +2. Se falhar, H1 6→5.)
2. **Corrigir os números do pitch:** trocar 326 por 841 testes; dizer de onde vêm os 14h do slide 2; dar o recorte dos 91%; trocar "R$ 100/mês vs R$ 146/h" por "paga-se se evitar 41 min parado por caminhão por mês"; dizer quem fica com os R$ 525; traduzir t·h, franquia e CCO. (Protege H3 em 8.)
3. **Fechar com o resultado, não com a URL:** R$ 525 por entrega, R$ 113 mil por mês numa frota de 50 e um piloto de 4 semanas como próximo passo. Ensaiar cinco respostas de 15 s: voz, quem paga, sem sinal, transcrição (README:42) e histórico do monorepo. (H4 +1.)
4. **Garantir os quatro no local (X9)** e o print do Discord sobre o monorepo (X1) no celular.
5. Até 15/12: nenhum repositório privado, arquivado ou apagado (X4). Depois da final, rodar `/registrar` para web, backend e mobile, porque os STATUS estão em 28-30/11.
