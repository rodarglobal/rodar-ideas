# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2316.md`](docs/report/judge-20261129-2316.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d0h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam cerca de 24h43. Sem ele, o projeto é desclassificado.
- A demo pública agora tem prova com ligação real (`evidence/demo-ao-vivo-2026-11-29.md` no backend), mas a prova é de `ba5c80f`. No ar está `9e38349` (gateway de voz assinado), e nenhuma sessão de voz passou por ele. Se api e worker não lerem o mesmo `AUTH_SEGREDO`, a voz fica muda.
- A voz da avaliação depende do saldo da chave OpenAI (o LiveKit Inference está em 429). Não há teto global de custo, e o IP vem de `X-Forwarded-For[0]`. `/demo/ligar` liga para qualquer celular BR sem login real (RISCO X6 alto).
- O README do backend fala só em Gemini Live, mas a evidência mostra `gpt-live-1` na OpenAI. Faltam OpenAI e Twilio SIP em "Serviços externos" e `/demo/*` em "Simulado". A evidência nova não está linkada no README.
- O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 17/20 (`51ae3c5`, só docs; no ar `9e38349`) | Falta provar `9e38349` com uma ligação real, alinhar o README à evidência (GPT-Live, SIP, `/demo/*`, link da evidência) e pôr o link do vídeo. Pesam também o IP falsificável e a falta de teto global | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`033c898`, no ar) | O stream corrigido funcionou na ligação 53, mas falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Uma ligação real pelo tour em `9e38349` (uma com doca e, se der, uma "alô, tchau"), acrescentada a `evidence/demo-ao-vivo-2026-11-29.md` com o `sha` (H1 7→8 = +1). Se a voz ficar muda, conferir o `AUTH_SEGREDO` comum a api e worker.
2. Vídeo de até 3 min gravado logo depois, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abrir com o caminhão parado na doca e usar a cena da ligação 53 ("Doca 1 daqui 20 minutos"), fechando na estadia em R$.
3. Depois de gravar, um único commit de documentação por repo e parar: link do vídeo, link da evidência nova, GPT-Live e SIP em "Serviços externos", `/demo/*` em "Simulado".
4. Fechar o X6 e o custo pela configuração: saldo e alarme de gasto na chave OpenAI, trunk esvaziado em produção ou login real em `/demo/ligar` (X6 RISCO→OK).
5. Documentar no `infra/README.md` como desligar tour, ligação e reserva só pela configuração durante o congelamento (01/12 a 12/12), e rodar `/registrar` em backend, web e mobile.
