# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-0834.md`](docs/report/judge-20261130-0834.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 15h25

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- A voz da demo está sem crédito nas duas fontes (LiveKit Inference 429 e OpenAI `credit_balance_exhausted`, registrado em `1ac98d2`). Hoje o júri vê o aviso "sem crédito" e o tour em texto, não o agente falando. H1 caiu de 7 para 6.
- A produção ainda está em `51ae3c5` (`/health`), e o deploy de `617bcd6` não tinha subido às 08h34. Nenhuma sessão de voz real passou pelo gateway assinado nem pelo código novo.
- `/demo/ligar` liga para qualquer celular BR sem login real, e a voz de quem atende vai à OpenAI sem declaração (RISCO X6 alto). Recarregar o saldo reabre esse caminho: teto e trunk têm de vir juntos.
- O README do backend se contradiz sobre o modelo de voz (Gemini nas linhas 28/62, OpenAI no resto), e no web seguem o link do menu por `/login` e o cartão "A causa é a falta de aviso.". O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`617bcd6`; no ar ainda `51ae3c5`) | Voz sem crédito nas duas fontes, deploy de `617bcd6` pendente e sem sessão real registrada. Falta alinhar o README (GPT-Live, SIP, `/demo/*`, link da evidência) e pôr o link do vídeo. Pesam o filtro de log que pode não ver loggers filhos, o IP falsificável e a falta de teto global | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`score.md` de `27b37b4`; mantido pelo judge projeto em `9e47bef`) | O aviso de voz indisponível entrou bem, mas a voz está sem crédito. O link "Demo do app mobile" do menu passa por `/login`, o cartão "A causa é a falta de aviso." exagera o relato, e falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Se a voz não voltar a tempo, montem com a gravação das ligações 53 e 54. Abrir com o caminhão parado na doca ("11h40 em média, até 10 dias no pior relato de Itu"), mostrar a ligação ("Doca 1 daqui 20 minutos") e fechar na estadia em R$.
2. Recarregar o crédito de voz hoje (OpenAI ou LiveKit Inference), com alarme e teto até 12/12, sem commit. Depois que o `/health` mostrar `617bcd6`, uma ligação real pelo tour, registrada em `evidence/demo-ao-vivo-2026-11-29.md` com o `sha` (H1 6→8 = +2).
3. Junto com a recarga, fechar o `/demo/ligar` pela configuração: trunk restrito ou teto global de custo (X6 RISCO→OK, e protege a demo de 01/12 a 12/12).
4. Depois de gravar, um único commit de documentação e texto por repo, e parar: link do vídeo e da evidência, GPT-Live e SIP em "Serviços externos", `/demo/*` em "Simulado", link "Demo do app mobile" para `/mobile-web` e o cartão "A causa é a falta de aviso." fiel ao relato (protege H1 e H3 7).
5. Não mexer mais no código de voz sem prova ao vivo. Rodar `/registrar` em backend, web e mobile.
