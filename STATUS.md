# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 27 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-2004.md`](docs/report/judge-20261130-2004.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 3h55

**Alertas:**
- O vídeo existe (`youtu.be/1K5iVs-vpV0`, no README do rodar-web desde `b06a1a6`) e abre sem login. Falta conferir que tem no máximo 3:00 e mostra o produto funcionando, e pôr o link no painel (X7/S5, *precisa de humano*).
- Todo push no backend faz deploy e reinicia a voz. No ar está `c659e1a`, em dia com a main. Se mexerem no README do backend, que seja até 23h00, conferindo o `sha` no `/health`.
- O README do rodar-web (l.42) diz que a fala do visitante "não é gravada nem transcrita", mas o backend transcreve. O `/llms.txt` público diz "robôs avaliadores" e não tem o link do vídeo.
- A voz é a porta de entrada recomendada e não está provada na versão publicada, e o crédito não foi reconferido. Se falhar, H1 cai de 6 para 5.
- O `rodar-keycloak` não deve ser submetido no S3. O X2 continua *precisa de humano*.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`cf667a3`; a HEAD `c659e1a` só muda 2 linhas do README; no ar, `c659e1a`) | Falta a prova de um tour e de uma ligação reais na versão publicada. O README não tem o link do vídeo (l.59) | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`b06a1a6`, a HEAD) | A voz e o modo LIVE na URL pública não foram testados. O vídeo não está na tabela *Para o júri*. "Nem transcrita" e "robôs avaliadores" seguem no ar | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`647743f`, a HEAD) | O README não tem o link do vídeo (l.49). O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, em `3b55203`) | Não está ligado à demo. O README não tem dependências, vídeo nem a separação de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Conferir o vídeo em aba anônima (≤ 3:00, produto funcionando, sem dado pessoal real) e pôr o link no painel, com S1, S2, S3 (web, backend, mobile), S4 (`/home`) e S6 (X7/S5; evita a nota zero; se precisar re-cortar com o produto na tela, H4 5→6/7).
2. Conferir o crédito de voz e fazer, sem commit, um tour com voz, uma ligação e o teste do modo LIVE na URL pública (H1 6→7). Se falhar, recomendar **Só texto** no README do web (evita H1 6→5).
3. Um único commit de README até 23h00, e depois parar: vídeo na tabela *Para o júri* do web, correção de "nem transcrita" e "robôs avaliadores", link do vídeo no `/llms.txt`, no mobile (l.49) e, se der tempo, no backend (l.59, conferindo o deploy).
4. Decidir o X2 e confirmar o time no painel (X9).
5. Rodar `/registrar` para web, backend e mobile (em `rodar-ideas`, não nos repos de código).
