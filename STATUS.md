# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-1023.md`](docs/report/judge-20261130-1023.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 13h36

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- A origem no UNMUTE by Agora saiu dos quatro READMEs e do rodapé da `/home` às 10h21. Os merges se chamam "tira-unmute" e os commits antigos citam o evento. Não é FALHA pelas regras escritas, mas o X2 passou para *precisa de humano*. Decidam se mantêm a remoção e, havendo dúvida, perguntem em oi@hackbrasil.com.
- A voz ao vivo segue sem prova, e o STATUS do web registra que está sem crédito. O deploy de `933556e` está no ar (`/health` 200, banco ok). H1 fica em 6.
- X6 OK com ressalva: `/auth/sso` não pede senha (com teto de ligações).
- Os STATUS de web e mobile e o `score.md` do mobile (28/11) estão atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`933556e`, HEAD `8988bcc` só com README) | Falta um tour e uma ligação reais em `933556e`, registrados em `evidence/`, e falta o link do vídeo (l.44). Pesam o estado da demo em memória por processo e os defeitos herdados de `voice_agent.py` | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`4d9ea6f`) | Falta o link do vídeo (l.39). O OCOREN no modo API não foi conferido contra o backend publicado. A voz está sem crédito | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (estimativa do judge projeto, em `516e0af`) | A demo agora aponta para a Vercel (200). O e2e de voz real só rodou localmente, há `.pyc` versionado e falta o vídeo (l.38) | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, em `0a49e3a`) | O mobile só usa o keycloak atrás de uma flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca, mostrem o `/demo` com os R$ 525 e a ligação ao recebedor, e fechem no OCOREN.
2. Pôr crédito na voz e provar um tour e uma ligação em `933556e`, sem commit, registrando em `evidence/` com o `sha` (H1 6→8 = +2).
3. Um único commit de README por repo antes das 23h59, com o link do vídeo, o da prova de voz e, se decidirem, a linha de origem de volta. Depois, parar (S5 e X2).
4. Não mexer mais em código nem nas telas. Tetos e crédito só pela configuração (X8).
5. Rodar `/registrar` em backend, web e mobile e decidir no painel se o keycloak entra (S3).
