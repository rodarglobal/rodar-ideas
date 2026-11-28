# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261128-1235.md`](docs/report/judge-20261128-1235.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 2d11h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- O link `rodarglobal.github.io/rodar-mobile` dá 404 pela 13ª rodada, porque a Pages não está ativada.
- A demo pública tem o Twilio ligado e `ligar_recebedor_na_aproximacao: true`. Confirmem que o 3º nível não disca para um número fictício que possa existir (X6).
- O smoke do web foi corrigido em `72ee3cd`, e a correção está certa pela leitura do código, mas ninguém viu o job verde no Actions nesta rodada. Confirmem.
- Bom: o `/health` público está em `8a91787`, a HEAD do backend, e a negação dos alertas não engole mais um defeito real.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 18/20 | Falta o vídeo. `_FILA_NA_DOCA` e o ramo `complemento` seguem sem tratar negação. A 5e falha 1 em 4 | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (judge projeto, em `431969e`) | Falta confirmar a CI verde. O contrato do modo API e o `ReceiverCallPhone` estão sem teste. A l.239 do README está desatualizada. Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 13/20 | O link da demo dá 404. O e2e de voz real foi só local. O `.idea/` e um `.pyc` estão versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (S5/X7; H4 3→6). Roteiro:
   - a doca em uma frase;
   - a voz real no celular contra o CloudFront;
   - o painel em modo API com o escalonamento;
   - o recebedor, o real em `/recebedor?ligacao=<id>` ou o simulado com rótulo;
   - a estadia em R$ com o OCOREN.
2. Link do mobile vivo: ativar a Pages ou apontar para `rodar-web-beta.vercel.app/mobile-web`. Depois, uma rodada de "Testar ao vivo (LiveKit)" contra o CloudFront, registrada em `evidence/` (S4; H1 7→8).
3. Conferir o destino do PSTN Twilio em produção (X6).
4. Em 29/11:
   - confirmar a CI do web verde no Actions;
   - pôr a negação em `_FILA_NA_DOCA` e em `tasks.py:283`;
   - criar o teste de contrato `/cco/estado` e o teste do `ReceiverCallPhone`;
   - tirar o `.idea/` e o `.pyc` do mobile.

   Isso protege H2 7 e abre H2 7→8.
5. Rodar `/registrar rodar-mobile` e registrar a troca Agora → LiveKit com `/adr`.
