# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2232.md`](docs/report/judge-20261129-2232.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d1h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam cerca de 25 horas. Sem ele, o projeto é desclassificado. Gravem só depois de o `/health` mostrar o `sha` final e de um tour completo com ligação.
- O falso positivo piorou (backend `ba5c80f`): com a ligação caindo sozinha no "tchau", um "Alô? Quem fala? Tchau" vira `respondida`, e o AvisAI repete isso em voz alta (web `3c494bb`). O `ligacao_nao_atendida`, que é a prova para a estadia, deixa de sair.
- Novo: `/v1/voice/encerrar` muda estado sem autenticação e, sem o header, pega a sessão mais recente. O `INTERRUPT` continua preso no `speech_lock`, sem teste, e as versões do LiveKit SDK continuam sem fixar.
- A causa do esgotamento de crédito continua aberta: não há teto global, o IP vem de `X-Forwarded-For[0]` e a reserva usa a mesma `LLM_API_KEY`. `/demo/ligar` liga para qualquer celular BR sem login real (RISCO X6 alto).
- Às 22h33 a produção estava em `eb2109e`, um commit atrás da main (`ba5c80f`). Não há tour nem ligação real com `sha` em `evidence/`.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`ba5c80f`) | O fallback por transcrição aceita "alô, tchau" como resposta, e a despedida automática torna isso mais provável. `/v1/voice/*` sem autenticação. `INTERRUPT` preso no lock e sem teste. SDK sem versão fixa, sem teto global, IP falsificável. README sem OpenAI Realtime/GPT-Live e Twilio SIP. Commit ainda não está no ar. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (judge projeto, em `3c494bb`) | O resumo da ligação e a máscara do +55 têm testes das funções puras, mas a página não tem teste e não há teste de contrato com `/cco/estado`. O README se contradiz (l.313 "sem SIP"; l.184 e 281 "Agora RTC"). Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, depois do deploy final, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca e fechem no resumo falado, na ligação caindo no "até mais" e na estadia em R$.
2. Um último commit de correção no backend: fallback só com doca, previsão ou `nao_recebe` (teste com "alô, tchau"), segredo em `/v1/voice/*`, `INTERRUPT` fora do `speech_lock`, versões fixas. Depois, um tour completo no ar registrado em `evidence/` com o `sha` (H1 7→8 = +1; H2 7→8 = +1).
3. Blindar `/demo/ligar` ou deixar o trunk vazio em produção (503) e esconder o cartão; teto global e IP pelo `CloudFront-Viewer-Address` (X6 RISCO→OK).
4. Corrigir as declarações dos READMEs: backend (OpenAI Realtime/GPT-Live e Twilio SIP em serviços externos, l.78 e 475, `/demo/*` em simulado) e web (l.184, 281 e 313).
5. Documentar no `infra/README.md` como desligar tour, ligação e reserva só pela configuração durante o congelamento (01/12 a 12/12), e rodar `/registrar` em backend e mobile.
