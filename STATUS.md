# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2309.md`](docs/report/judge-20261129-2309.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d0h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam cerca de 24h50. Sem ele, o projeto é desclassificado.
- O backend `9e38349` (gateway de voz assinado) ainda não está no ar: às 23h10 o `/health` mostra `ba5c80f`. Se api e worker não lerem o mesmo `AUTH_SEGREDO`, toda chamada do worker volta 401 e a voz fica muda. Provem com uma sessão real antes de gravar.
- Sem teto global de custo, IP vindo de `X-Forwarded-For[0]`, reserva com a mesma `LLM_API_KEY`. `/demo/ligar` liga para qualquer celular BR sem login real (RISCO X6 alto), e o trunk continua configurado em produção.
- README do backend sem OpenAI Realtime/GPT-Live e Twilio SIP em serviços externos (l.76, 79 e 131), e sem `/demo/*` em simulado.
- Nenhum tour nem ligação real com `sha` em `evidence/`. O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 17/20 (`9e38349`; no ar ainda `ba5c80f`) | Subiu de 16: "alô, tchau" não vira resposta, `/v1/voice/*` com HMAC, `INTERRUPT` fora do lock, SDK fixado, tudo com teste. Falta provar no ar (tudo ou nada pelo `AUTH_SEGREDO`), IP falsificável, sem teto global, declarações incompletas, vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`033c898`, no ar) | Falta conferir o tour com ligação real na URL pública depois da correção do stream, e o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Esperar o `/health` mostrar `9e38349` e fazer um tour real com ligação (uma com doca, uma com "alô, tchau"), registrado em `evidence/` com o `sha` (H1 7→8 = +1). Se a voz ficar muda, conferir o `AUTH_SEGREDO` comum a api e worker.
2. Vídeo de até 3 min gravado logo depois, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca e fechem na ligação caindo no "até mais" e na estadia em R$.
3. Depois de gravar, parar o código: só commit de documentação até 30/11 23h59 (link do vídeo, declarações do backend, `AUTH_SEGREDO` obrigatório para a voz).
4. Fechar o X6 pela configuração: esvaziar o trunk em produção (503; o web esconde o cartão) ou exigir login real em `/demo/ligar`; teto global de custo (X6 RISCO→OK).
5. Documentar no `infra/README.md` como desligar tour, ligação e reserva só pela configuração durante o congelamento (01/12 a 12/12), e rodar `/registrar` em backend, web e mobile.
