# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-1652.md`](docs/report/judge-20261130-1652.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 7h07

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado. O OK do `check-rules` no rodar-web é falso positivo.
- Os READMEs de backend (l.8) e mobile (l.25) dizem que o rodar-web tem o "vídeo de apresentação". Ainda não tem.
- Os READMEs mandam o jurado para `/dashboard/mobile-demo` com **Começar com voz**. Nenhuma sessão de voz real passou pela versão publicada, e o crédito não foi reconferido. Se falhar, H1 cai de 6 para 5.
- X2 continua *precisa de humano*: a origem no UNMUTE foi removida, e o rastro "tira-unmute" ficou no histórico. X6 está OK com ressalva (`/auth/sso` sem senha, com teto).
- O STATUS (`7cc5f45`) e o `score.md` (28/11) do mobile estão atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`6c01e0f`) | Falta registrar em `evidence/` um tour e uma ligação reais na versão no ar, e falta o link do vídeo (l.51). Pesam o estado da demo em memória por processo e os defeitos herdados de `voice_agent.py` | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`d8041b4`; a HEAD `75fd987` só muda a frase do README) | Falta o link do vídeo (l.45). O README promete a voz e o modo LIVE na URL pública, e nenhum dos dois foi testado | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (estimativa do judge projeto, em `e34b390`) | O e2e de voz real só rodou localmente. Há um `.pyc` versionado, e falta o link do vídeo (l.42) | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, em `0a49e3a`) | O mobile só usa o keycloak atrás de uma flag. Faltam dependências, demo, vídeo e terceiros no README. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Parar os commits de README e gravar já o vídeo de até 3 min, com o link no painel (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca e mostrem os R$ 525, a ligação ao recebedor e o OCOREN.
2. Testar a voz e o modo LIVE na URL pública, sem commit, com um tour e uma ligação, e registrar a prova (H1 6→8 = +2). Confirmem o crédito antes. Se falhar, recomendem **Só texto** nos READMEs (evita H1 6→5).
3. Um único commit de README nos três repos antes das 23h30: o link do vídeo no lugar dos comentários (web l.45, backend l.51, mobile l.42) e o link da prova de voz. Depois, parar (S5, X8).
4. No painel: S1, S3 (web, backend e mobile, sem o keycloak), S4 com `/home` como link principal e S6. Decidir o X2: devolver a linha de origem ou perguntar em oi@hackbrasil.com.
5. Rodar `/registrar rodar-mobile` (em `rodar-ideas`, não em código).
