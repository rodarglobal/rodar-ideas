# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261128-1358.md`](docs/report/judge-20261128-1358.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 2d10h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- `/demo/ligar` (backend `a68df4e`) liga para qualquer celular BR e grava a fala de quem atende em leitura aberta. O limite por IP é contornável (`X-Forwarded-For[0]`). Está em 404 agora, mas vira RISCO X6 real no próximo deploy. Blindem ou deixem o trunk vazio em produção.
- A demo pública está quebrada neste momento: o web `e2095ad` já está na Vercel e chama `POST /demo/sessao`, mas o `/health` ainda está em `66e13fb` (404). A voz ao vivo e o cartão "Receba a ligação" falham até o deploy do backend.
- No fluxo do produto, o recebedor continua não atendendo (`recebedor_modo=rtc`, `nao_atendida`). O destino do PSTN Twilio do 3º nível segue sem confirmação (X6).

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 | `/demo/ligar` e `/demo/sessao` sem blindagem (IP falsificável, limite em memória e global, transcrição aberta, reset da rota 2). `a68df4e` ainda não está no ar. O recebedor do fluxo do produto não atende. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 14/20 (judge projeto, em `e2095ad`) | A voz ao vivo depende de `/demo/sessao`, sem fallback, e o 404 não está mapeado no `RealCallCard`. Não há teste de contrato com o backend. Volta a 15 com o backend no ar. Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. O `.idea/` e um `.pyc` estão versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (S5/X7; H4 3→6). Roteiro:
   - a doca em uma frase;
   - a voz real no celular contra o CloudFront;
   - a ligação real ao "recebedor" no celular de alguém do time;
   - o escalonamento e o operador em `/dashboard/operator`;
   - a estadia em R$ com o OCOREN.
2. Blindar `/demo/ligar` e `/demo/sessao` antes do deploy (X6 RISCO→OK; H2 7→8):
   - IP do `CloudFront-Viewer-Address` ou do último `X-Forwarded-For`;
   - sem `FALA_RECEBEDOR` em leitura aberta (token de leitura por ligação);
   - teto por hora no Postgres e sem reset da rota 2 com sessão ativa;
   - fallback do `liveVoice` e erro 404 mapeado no web.

   Se não couber até 29/11, trunk vazio em produção (503) e a ligação só no vídeo.
3. Backend no ar e prova da ligação contra a AWS, em 29/11 (H1 7→8):
   - `/health` no `sha` da HEAD, com `sip_configurado`;
   - uma ligação real registrada em `evidence/`;
   - a chegada do fluxo do produto ligando por SIP para um número do time;
   - "Recebedor avisado" só depois do atendimento.
4. Ordem de deploy na reta final: backend primeiro, conferir o `/health` e só então o web. Teste de contrato web↔backend com respostas reais (protege H2).
5. Rodar `/registrar` no backend e no web e registrar a troca Agora → LiveKit com `/adr`.
