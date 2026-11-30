# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2249.md`](docs/report/judge-20261129-2249.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d1h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam cerca de 25 horas. Sem ele, o projeto é desclassificado. Às 22h50 web (`033c898`) e backend (`ba5c80f`) estão no ar com a HEAD da main: é a janela para gravar, depois de 2 ou 3 tours com ligação real em aba anônima.
- Falso positivo sem mudança: um "Alô? Quem fala? Tchau" vira `respondida` no backend, e o tour do web repete a frase. O `ligacao_nao_atendida`, que é a prova para a estadia, deixa de sair.
- `/v1/voice/encerrar`, `/turn` e `/tool` sem autenticação. `INTERRUPT` preso no `speech_lock`, sem teste. LiveKit SDK sem versão fixa.
- Sem teto global de custo, IP vindo de `X-Forwarded-For[0]`, reserva com a mesma `LLM_API_KEY`. `/demo/ligar` liga para qualquer celular BR sem login real (RISCO X6 alto), e o trunk continua configurado em produção.
- Nenhum tour nem ligação real com `sha` em `evidence/`. O STATUS de web, backend e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`ba5c80f`, no ar) | O fallback por transcrição aceita "alô, tchau" como resposta. `/v1/voice/*` sem autenticação. `INTERRUPT` preso no lock e sem teste. SDK sem versão fixa, sem teto global, IP falsificável. README sem OpenAI Realtime/GPT-Live e Twilio SIP. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`033c898`, no ar) | Subiu de 15: bug do stream em produção corrigido, cartão some no 503, contrato `/cco/estado` testado, README coerente. Falta conferir o tour com ligação real na URL pública depois da correção, e o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre o que está no ar agora, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Antes, 2 ou 3 tours com ligação real. Abram com o caminhão parado na doca e fechem no resumo falado, na ligação caindo no "até mais" e na estadia em R$.
2. Um último commit de correção no backend: fallback só com doca, previsão ou `nao_recebe` (teste com "alô, tchau"), segredo em `/v1/voice/*`, `INTERRUPT` fora do `speech_lock`, versões fixas. Depois, um tour real registrado em `evidence/` com o `sha` (H1 7→8 = +1; H2 7→8 = +1).
3. Depois de gravar, esvaziar o trunk em produção (503; o web já esconde o cartão) ou exigir login real em `/demo/ligar`; teto global e IP pelo `CloudFront-Viewer-Address` (X6 RISCO→OK).
4. Corrigir as declarações do README do backend: OpenAI Realtime/GPT-Live e Twilio SIP em serviços externos (l.78 e 475), `/demo/*` em simulado.
5. Documentar no `infra/README.md` como desligar tour, ligação e reserva só pela configuração durante o congelamento (01/12 a 12/12), e rodar `/registrar` em web, backend e mobile.
