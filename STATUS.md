# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 27 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-2053.md`](docs/report/judge-20261130-2053.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 3h05

**Alertas:**
- O link do vídeo (`youtu.be/1K5iVs-vpV0`) está nos quatro READMEs e abre sem login. Falta conferir que tem no máximo 3:00 e mostra o produto funcionando, e pôr o link no painel (X7/S5, *precisa de humano*). Os READMEs o chamam de "explicação do projeto", o que soa como apresentação e não como demo.
- A voz é a porta de entrada recomendada e não foi provada no `sha` publicado (`0ad28e5`). O crédito não foi reconferido. Se falhar, H1 cai de 6 para 5.
- Não mexam mais no backend: cada push faz deploy e reinicia a voz. O que está no ar, `0ad28e5`, está em dia com a main.
- O README do rodar-web (l.42) ainda diz que a fala do visitante "não é gravada nem transcrita", mas o backend transcreve.
- O `rodar-keycloak` não deve ser submetido no S3. O X2 continua *precisa de humano*.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`cf667a3`; a HEAD `0ad28e5` só acrescenta o link do vídeo no README; no ar, `0ad28e5`) | Não há prova de um tour e de uma ligação reais na versão publicada | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`248b065`, a HEAD) | A voz e o modo LIVE não foram testados na URL pública. Continua a frase "nem transcrita" (l.42) | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`647743f`; a HEAD `ac40a2f` só acrescenta o link do vídeo) | O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, em `f65ff6c`) | Não está ligado à demo. O README não tem dependências nem separação de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Conferir o vídeo em aba anônima (≤ 3:00, produto funcionando, sem dado pessoal real) e preencher o painel: link do vídeo, S1, S2, S3 (web, backend e mobile), S4 (`/home`) e S6. Isso evita a nota zero (X7/S5). Se for preciso recortar com o produto na tela, H4 sobe de 5 para 6 ou 7.
2. Conferir o crédito de voz e fazer, sem commit, um tour com voz, uma ligação e o teste do modo LIVE na URL pública (H1 6→7). Se falhar, fazer um único push no web até 23h00, recomendando **Só texto** e corrigindo "nem transcrita" (evita H1 6→5).
3. Depois disso, nenhum commit. Ensaiar o tour do jurado e trocar o título do vídeo no YouTube para um que fale da doca (sem commit).
4. Decidir o X2 e confirmar o time no painel (X9).
5. Rodar `/registrar` para web, backend e mobile (em `rodar-ideas`, não nos repos de código).
