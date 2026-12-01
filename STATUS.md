# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 27 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-2312.md`](docs/report/judge-20261130-2312.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 47 min

**Alertas:**
- O painel do Hack Brasil precisa ter o **mesmo** vídeo dos READMEs (`youtu.be/88lBMsY6Y_I`), com no máximo 3:00 e o produto funcionando (X7/S5, *precisa de humano*). O antigo (`1K5iVs-vpV0`) também está público e tem o mesmo título, o que facilita a troca por engano.
- **Nenhum push a partir de agora.** Depois de 23h59 qualquer commit é X8 e desclassifica.
- A voz é a porta de entrada recomendada e não foi provada no `sha` publicado (`0ad28e5`). Se falhar, H1 cai de 6 para 5. Resolve-se no provedor, sem commit.
- O README do rodar-web (l.42) diz que a fala do visitante "não é gravada nem transcrita", mas o backend transcreve. Ficou sem correção.
- O `rodar-keycloak` não deve entrar no S3. O X2 continua *precisa de humano*.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`cf667a3`; até a HEAD `d931156` só mudou o README; no ar, `0ad28e5`, mesmo código) | Não há prova de um tour e de uma ligação reais na versão publicada | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`559ca8a`, a HEAD) | A voz e o modo LIVE não foram testados na URL pública. Continua a frase "nem transcrita" (l.42) | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`647743f`; a HEAD `cfc85a8` só troca o link do vídeo) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, em `b9b5639`) | Não está ligado à demo. O README não tem dependências nem separação de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Antes das 23h50: pôr `youtu.be/88lBMsY6Y_I` no painel, conferir em aba anônima que dura no máximo 3:00 e mostra o produto, preencher S1, S2, S3 (web, backend e mobile), S4 (`/home`) e S6 e enviar. Isso evita a nota zero (X7/S5).
2. Sem commit: tour com **Começar com voz** e uma ligação na URL pública. Se falhar, recarregar o crédito do LiveKit ou da OpenAI (evita H1 6→5; se funcionar, H1 6→7).
3. Depois de 23h59, nenhum commit até 12/12 (X8). Trocar o título do vídeo no YouTube para um que fale da doca e manter Vercel, AWS e crédito de voz no ar.
4. Confirmar o time no painel (X9) e registrar a decisão sobre o X2.
5. Rodar `/registrar` para web, backend e mobile (em `rodar-ideas`, não nos repos de código), e escrever o roteiro da final no `PLAN.md`.
