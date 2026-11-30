# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2106.md`](docs/report/judge-20261129-2106.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d2h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam 26 horas. Sem ele, o projeto é desclassificado. Gravem só depois de o `/health` mostrar o `sha` final.
- Regressão nova no backend (`98774e6`): o `INTERRUPT` espera a fala em andamento terminar. A resposta do CCO, as mensagens e o retorno da ligação podem atrasar. Não há teste para isso.
- A causa do esgotamento de crédito continua aberta: não há teto global no `/demo/tour` nem no `/demo/sessao`, o IP vem de `X-Forwarded-For[0]`, e a reserva usa a mesma `LLM_API_KEY` do texto. Ponham alarme de gasto hoje.
- `/demo/ligar` está em produção sem login real, liga para qualquer celular BR e expõe a fala de quem atende em leitura aberta. RISCO X6 alto.
- Nenhum tour nem ligação real provados contra a AWS em `evidence/`. Às 21h06 a produção estava em `091fa5b`, e o web já estava em `9355b22`.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`98774e6`) | Confirmação de fala com 4 testes, mas `INTERRUPT` preso no lock sem teste e o commit ainda não está no ar. Sem teto global, IP falsificável, limitador em memória, transcrição aberta, módulo privado do SDK e versões sem fixar. README sem OpenAI Realtime e Twilio SIP. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (judge projeto, em `9355b22`) | O tour espera a confirmação do agente (2 testes, só das funções puras). Faltam o teste de contrato de `/cco/estado` e o cache negativo da Routes API. O README se contradiz (l.313 "sem SIP"; l.184 e 281 "Agora RTC"). Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Se a voz em produção falhar na gravação, usem a voz real no Galaxy A15 e digam isso no vídeo.
2. Um último commit de correção no backend: `INTERRUPT` fora do `speech_lock` com teste, teto global de sessões, IP pelo `CloudFront-Viewer-Address`, versões fixas. Depois, um tour completo no ar registrado em `evidence/` com o `sha` (H1 7→8 = +1; H2 7→8 = +1; evita 7→5).
3. Blindar `/demo/ligar` ou deixar o trunk vazio em produção (503) e esconder o cartão. Nada de `FALA_RECEBEDOR` da Demo em leitura aberta (X6 RISCO→OK).
4. Corrigir as declarações dos READMEs: backend (OpenAI Realtime e Twilio SIP em serviços externos, l.475, `/demo/*` em simulado) e web (l.184, 281 e 313, total de testes).
5. Documentar no `infra/README.md` como desligar tour, ligação e reserva só pela configuração durante o congelamento (01/12 a 12/12), e rodar `/registrar` nos três repos.
