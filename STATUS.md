# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2347.md`](docs/report/judge-20261129-2347.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 24h10

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- A produção está em `51ae3c5` (`/health` todo `true`), mas nenhuma sessão de voz real passou pelo gateway assinado (`9e38349`). A prova com ligação real é de `ba5c80f`. Se api e worker não lerem o mesmo `AUTH_SEGREDO`, a voz fica muda.
- O link "Demo do app mobile", no menu da home, passa por `/login` para quem não tem sessão. E o cartão novo "A causa é a falta de aviso." (`27b37b4`) afirma mais do que o `evidence/validacao-campo.md` sustenta.
- A voz da avaliação depende do saldo da chave OpenAI (o LiveKit Inference está em 429). Não há teto global de custo, e o IP vem de `X-Forwarded-For[0]`. `/demo/ligar` liga para qualquer celular BR sem login real (RISCO X6 alto).
- O README do backend fala só em Gemini Live, mas a evidência mostra `gpt-live-1` na OpenAI. Faltam OpenAI e Twilio SIP em "Serviços externos" e `/demo/*` em "Simulado". O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 17/20 (`51ae3c5`, no ar) | Falta provar a versão no ar com uma ligação real, alinhar o README à evidência (GPT-Live, SIP, `/demo/*`, link da evidência) e pôr o link do vídeo. Pesam também o IP falsificável e a falta de teto global | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`27b37b4`, no ar) | O link "Demo do app mobile" do menu passa por `/login`, o cartão "A causa é a falta de aviso." exagera o relato, e falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abrir com o caminhão parado na doca ("11h40 em média, até 10 dias no pior relato de Itu"), mostrar a ligação real ("Doca 1 daqui 20 minutos") e fechar na estadia em R$.
2. Antes de gravar, uma ligação real pelo tour na versão no ar, registrada em `evidence/demo-ao-vivo-2026-11-29.md` com o `sha` (H1 7→8 = +1). Se a voz ficar muda, conferir o `AUTH_SEGREDO` comum a api e worker.
3. Antes de gravar, no web: link "Demo do app mobile" de volta para `/mobile-web` ou `DEMO_ENTRY` e o cartão "A causa é a falta de aviso." fiel ao relato (evita H1 −1 e protege H3 7).
4. Depois de gravar, um único commit de documentação por repo e parar: link do vídeo, link da evidência, GPT-Live e SIP em "Serviços externos", `/demo/*` em "Simulado".
5. Fechar o X6 e o custo pela configuração: saldo e alarme de gasto na chave OpenAI, trunk esvaziado em produção ou login real em `/demo/ligar` (X6 RISCO→OK). Rodar `/registrar` em backend, web e mobile.
