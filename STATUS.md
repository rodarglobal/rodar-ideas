# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-0026.md`](docs/report/judge-20261129-0026.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d23h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam menos de 48h. Sem ele, o projeto é desclassificado.
- `/demo/ligar` está em produção, a um clique de `/demo` sem login. Liga para qualquer celular BR e expõe a fala de quem atende em leitura aberta. O limite por IP é contornável (`X-Forwarded-For[0]`) e fica em memória. RISCO X6 alto: blindem ou deixem o trunk vazio em produção antes de 30/11.
- `/demo/tour` não tem teto global, e cada `/demo/sessao` reinicia a rota 2. Um script ou dois jurados ao mesmo tempo deixam a Demo sem voz.
- Nenhuma ligação real foi provada contra a AWS. O cartão "Receba a ligação do agente" pode mostrar "não disponível" ao jurado.
- Bom sinal: backend `bd28856` e web `8f687f7` estão no ar na HEAD (`/health` e Vercel conferidos às 00h26), e a home agora mostra a fonte de cada número.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`bd28856`) | `/demo/ligar`, `/demo/sessao` e `/demo/tour` sem blindagem (IP falsificável, limite em memória, sem teto global, transcrição aberta, texto livre no `rodar.control`). Nenhuma ligação real provada contra a AWS. README desatualizado (l.36 e "Gemini Live" na tabela de serviços). Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (`8f687f7`) | 163/163 testes e seção Fontes na home. Faltam o teste de contrato de `/cco/estado` e o cache negativo da Routes API, e o README se contradiz (l.313 "sem SIP"; l.184 e 281 "Agora RTC"). Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (S5/X7; H4 3→6 = +3). Roteiro: a frase da home e um segundo das Fontes; `/demo` e o tour por voz; o celular de alguém do time tocando na ligação ao "recebedor"; o escalonamento em `/dashboard/operator`; a estadia em R$ com o OCOREN.
2. Blindar a Demo, que abre sem login (X6 RISCO→OK; H2 7→8 = +1): IP do `CloudFront-Viewer-Address` ou do último `X-Forwarded-For`; teto global de tours e de ligações por hora no Postgres; nada de `FALA_RECEBEDOR` em leitura aberta; etapas fechadas no `rodar.control`; sem reset da rota 2 com sessão ativa. Se não couber até 30/11, trunk vazio em produção (503) e cartão escondido.
3. Provar a ligação real no ar (H1 7→8 = +1): `sip_configurado` no `/health`, uma ligação real e um tour completo registrados em `evidence/` com o `sha`.
4. Corrigir as declarações do README do web (l.184, 281 e 313) e do backend (l.36 e a tabela de serviços externos), e manter a ordem de deploy: backend, depois `/health`, depois web.
5. Rodar `/registrar rodar-web` e registrar a troca Agora → LiveKit com `/adr`.
