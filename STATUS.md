# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261128-1727.md`](docs/report/judge-20261128-1727.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 2d6h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- `/demo/ligar` **está em produção** (`a68df4e`, 401 sem token; `/auth/sso` dá token sem senha). A Demo liga para qualquer celular BR e grava a fala de quem atende em leitura aberta. O limite por IP é contornável (`X-Forwarded-For[0]`) e fica em memória. RISCO X6 alto: blindem ou deixem o trunk vazio em produção.
- `/demo/tour` não tem teto global: um script esgota o crédito e a cota de agentes, e a Demo do jurado fica sem voz.
- O web `4ea4fe4` já está na Vercel e o backend `bd28856` ainda não (`/demo/tour` 404). O tour cai para texto, mas é o terceiro descompasso de deploy do dia.
- No fluxo do produto, o recebedor continua não atendendo (`recebedor_modo=rtc`, `nao_atendida`).

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`bd28856`) | `/demo/ligar`, `/demo/sessao` e `/demo/tour` sem blindagem (IP falsificável, limite em memória, sem teto global no tour, transcrição aberta, texto livre no `rodar.control`). `bd28856` ainda não está no ar. Nenhuma ligação real provada contra a AWS. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (judge projeto, em `4ea4fe4`) | 156/156 testes. `tourVoice.ts` sem teste, sem teste de contrato com o backend, e o `liveVoice` sem fallback. Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (S5/X7; H4 3→6 = +3). Roteiro: a doca em uma frase; o tour por voz; o celular de alguém do time tocando na ligação ao "recebedor"; o escalonamento em `/dashboard/operator`; a estadia em R$ com o OCOREN.
2. Blindar a Demo já em produção (X6 RISCO→OK; H2 7→8 = +1): IP do `CloudFront-Viewer-Address` ou do último `X-Forwarded-For`; teto global de tours e de ligações por hora no Postgres; nada de `FALA_RECEBEDOR` em leitura aberta; etapas fechadas no `rodar.control`; sem reset da rota 2 com sessão ativa. Se não couber até 29/11, trunk vazio em produção (503).
3. Provar o produto no ar em 29/11 (H1 7→8 = +1): `/health` no `sha` da HEAD com `sip_configurado`, uma ligação real e um tour completo registrados em `evidence/`, e a chegada do fluxo do produto ligando por SIP para um número do time.
4. Ordem de deploy na reta final: backend primeiro, conferir o `/health` e só então o web. Teste de contrato web↔backend e fallback do `liveVoice` (protege H2).
5. Rodar `/registrar` no backend e no web e registrar a troca Agora → LiveKit com `/adr`.
