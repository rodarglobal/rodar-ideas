# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-1954.md`](docs/report/judge-20261130-1954.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 4h05

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado. O OK do `check-rules` no rodar-web é falso positivo. As seis últimas rodadas foram de documentação ou SEO, e nenhuma mudou a nota.
- Todo push no backend faz deploy e reinicia a voz, mesmo quando muda só o README (`c659e1a` vai reiniciar de novo; no ar está `7c49333`). Daqui até o fim, só o commit do link do vídeo.
- Três READMEs prometem o "vídeo de apresentação" no rodar-web: backend (l.8), mobile (l.25) e keycloak (l.24). Ele ainda não existe.
- O README do rodar-web (l.42) diz que a fala do visitante "não é gravada nem transcrita", mas o backend transcreve. O `/llms.txt` público ainda diz "robôs avaliadores", mesmo depois do push `f469a41`, que mexeu nessa frase. Corrijam os dois no commit final.
- A voz é a porta de entrada recomendada e não está provada na versão publicada. O crédito não foi reconferido. Se falhar, H1 cai de 6 para 5. O `rodar-keycloak` não deve ser submetido no S3. O X2 continua *precisa de humano*.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`cf667a3`; a HEAD `c659e1a` só muda 2 linhas do README; no ar, `7c49333`) | Falta a prova de um tour e de uma ligação reais na versão publicada. Falta o link do vídeo (l.59) | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`620ee7e`; a HEAD `09380ad` muda 10 linhas da versão em texto, conferidas) | Falta o link do vídeo (l.47). A voz e o modo LIVE na URL pública não foram testados. "Nem transcrita" e "robôs avaliadores" seguem no ar | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (`647743f`, a HEAD) | Falta o link do vídeo (l.49). O e2e de voz real só rodou com o backend local. O STATUS é de 28/11 | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto, em `3b55203`) | Não está ligado à demo. O README não tem dependências, vídeo nem a separação de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Gravar já o vídeo de até 3 min, publicar no YouTube sem login e pôr o link no painel (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca e mostrem os R$ 525, a ligação ao recebedor, a voz no app e o OCOREN. Até lá, nenhum push.
2. Conferir o crédito de voz e esperar o `/health` mostrar `c659e1a`. Durante a gravação, fazer um tour com voz, uma ligação e o teste do modo LIVE na URL pública, sem commit (H1 6→7/8). Se falhar, recomendar **Só texto** (evita H1 6→5).
3. Fazer um único commit de README por repo entre 23h00 e 23h30, e depois parar. Ele deve:
   - trazer o link do vídeo (web l.47, backend l.59, mobile l.49);
   - corrigir o "nem transcrita" e o "robôs avaliadores" do web;
   - se não houver vídeo, apagar "vídeo de apresentação" do backend (l.8), do mobile (l.25) e do keycloak (l.24).
4. No painel, preencher S1, S2, S3 (web, backend e mobile, sem o keycloak), S4 com `/home` como link principal e S6. Decidir o X2.
5. Rodar `/registrar` para web, backend e mobile (em `rodar-ideas`, não nos repos de código).
