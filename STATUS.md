# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-0944.md`](docs/report/judge-20261130-0944.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 14h15

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- O deploy de `933556e` traz uma migração nova (`uso_demo`). Às 09h44 o `/health` ainda mostrava `957486d`. Se a migração falhar, as rotas `/demo/*` respondem 500 e a entrada da demo cai. Confirmem o deploy e chamem `POST /demo/tour` uma vez.
- A voz ao vivo segue sem prova: nenhuma sessão real passou pelo código publicado desde `9e38349`, e o saldo de voz não foi confirmado. H1 fica em 6.
- O X6 caiu de RISCO alto para "OK com ressalva": a ligação da demo se anuncia, a fala não é gravada e a OpenAI está declarada. Fica a ressalva de que `/auth/sso` não pede senha.
- O README do backend já é coerente sobre o modelo de voz. Gravem o vídeo sobre web `5a27acd` e backend `933556e`, e congelem o código. O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`933556e`, deploy pendente) | Falta confirmar o deploy e a migração, e fazer um tour e uma ligação reais em `933556e`, registrados em `evidence/`. Falta o link do vídeo (l.44). Pesam o estado da demo em memória por processo e os defeitos herdados de `voice_agent.py` | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`5a27acd`) | Falta o link do vídeo (l.39). O OCOREN no modo API não foi conferido contra o backend publicado. Não há tour com ligação real registrado. O canal `fala_demo` e o 429 já batem com o backend | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real só rodou localmente, e `.idea/` e `.pyc` estão versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile só usa o keycloak atrás de uma flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca ("11h40 em média, até 10 dias no pior relato de Itu"). Mostrem o painel com os R$ 525 e a ligação ("Doca 1 daqui 20 minutos"), e fechem no OCOREN como prova da espera.
2. Provar a voz em `933556e` sem commit: confirmar o deploy e a migração, conferir 2048/4096 no `voice-agent`, garantir saldo com alarme e teto, fazer um tour e uma ligação reais e registrar em `evidence/` com o `sha` (H1 6→8 = +2).
3. Depois do vídeo e antes das 23h59, um único commit de documentação por repo, com o link do vídeo e o da prova de voz. Depois, parar (S5 nos READMEs; protege H1 e H2).
4. Não mexer mais no código de voz nem nas telas do web sem prova ao vivo. Os tetos da demo se ajustam pela variável de ambiente, sem commit (X8).
5. Rodar `/registrar` em backend, web e mobile e decidir no painel se o keycloak entra (S3).
