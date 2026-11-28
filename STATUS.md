# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261128-1312.md`](docs/report/judge-20261128-1312.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 2d10h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- O recebedor nunca atende na demo pública: em modo `rtc`, o link da sala não chega a ninguém, e toda ligação termina `nao_atendida` (H1).
- A demo pública tem o Twilio ligado e o 3º nível disca de verdade. Confirmem que o destino é um número do time e nunca o fictício `+5519900000002` (X6).
- O `/health` está em `8a91787`. O deploy de `66e13fb` ainda não tinha chegado às 13h12.
- Bom: o link do mobile agora abre (`/mobile-web`, 200), e o operador volta a atender o fallback RTC pelo LiveKit (`e284908`).

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 17/20 | O recebedor não recebe o link da sala. Há dois escalonamentos paralelos. Falta fallback no fim de `acompanhar_twilio`. A fila não trata negação. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (judge projeto, em `e284908`) | Não há teste de contrato com o backend (o operador ficou quebrado sem nenhum teste ver). `OperatorPage` e `ReceiverCallPhone` estão sem teste. Falta confirmar a CI verde. Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `7cc5f45`) | O e2e de voz real foi só local. O `.idea/` e um `.pyc` estão versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (S5/X7; H4 3→6). Roteiro:
   - a doca em uma frase;
   - a voz real no celular contra o CloudFront;
   - o painel em modo API com o escalonamento e o operador em `/dashboard/operator`;
   - o recebedor, real (item 2) ou simulado com rótulo;
   - a estadia em R$ com o OCOREN.
2. Fazer o recebedor atender, em 29/11 (H1 7→8):
   - `pagina_recebedor` no `/cco/estado` e um botão "Abrir recebedor" no painel, ou SMS pelo Twilio para um número do time;
   - o `chamados.monitorar` só registra;
   - uma rodada contra a AWS registrada em `evidence/`.
3. Conferir o destino do PSTN Twilio em produção (X6) e o `/health` no `sha` da HEAD.
4. Em 29/11, protegem H2 7 e abrem H2 7→8:
   - um teste de contrato web↔backend com fixtures reais;
   - a negação em `_FILA_NA_DOCA` e `tasks.py:283`;
   - o fallback no fim de `acompanhar_twilio`;
   - tirar o `.idea/` e o `.pyc` do mobile;
   - confirmar a CI do web verde.
5. Rodar `/registrar` nos três repos e registrar a troca Agora → LiveKit com `/adr`.
