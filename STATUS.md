# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-0929.md`](docs/report/judge-20261130-0929.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 14h30

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- A voz ao vivo segue sem prova. O `957486d` corrige uma causa real de voz muda (o worker tinha 0,5 vCPU e reiniciava sem parar), mas não está no ar: o `/health` mostra `617bcd6`. Ninguém registrou se as fontes de voz voltaram a ter crédito. H1 fica em 6.
- No deploy, confiram que a revisão nova do `voice-agent` mantém 2048/4096. Se não mantiver, a voz volta a ficar muda.
- `/demo/ligar` liga para qualquer celular BR sem login real, e a voz de quem atende vai à OpenAI sem declaração (RISCO X6 alto). Teto de gasto e trunk restrito têm de vir junto com qualquer recarga.
- O README do backend se contradiz sobre o modelo de voz. No web seguem o link do menu por `/login` e o cartão "A causa é a falta de aviso.". O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`957486d`; no ar ainda `617bcd6`) | Falta uma sessão de voz real em `957486d` com evidência, além do saldo de voz e da CPU 2 vCPU confirmados no deploy. Falta alinhar o README (GPT-Live, SIP, `/demo/*`, link da evidência, contagem de testes) e pôr o link do vídeo. Pesam o filtro de log, as tasks sem referência e o IP falsificável | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`score.md` de `27b37b4`; mantido pelo judge projeto em `9e47bef`) | O link "Demo do app mobile" do menu passa por `/login`, o cartão "A causa é a falta de aviso." exagera o relato, e falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` estão versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile só usa o keycloak atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Comecem a editar agora com a gravação das ligações 53 e 54. Abram com o caminhão parado na doca ("11h40 em média, até 10 dias no pior relato de Itu"), mostrem a ligação ("Doca 1 daqui 20 minutos") e fechem na estadia em R$.
2. Provar a voz em `957486d` sem commit: esperar o `/health` mostrar `957486d` e conferir 2048/4096 no `voice-agent`, garantir saldo com alarme e teto, fazer um tour com ligação real e registrar em `evidence/demo-ao-vivo-2026-11-29.md` com o `sha` (H1 6→8 = +2).
3. No mesmo passo da recarga, fechar o `/demo/ligar` pela configuração, com trunk restrito ou teto global (X6 RISCO→OK; protege a demo de 01/12 a 12/12).
4. Depois do vídeo, um único commit de documentação e texto por repo, e parar: link do vídeo e da evidência, GPT-Live e SIP em "Serviços externos", `/demo/*` em "Simulado", "Demo do app mobile" apontando para `/mobile-web` e o cartão "A causa é a falta de aviso." fiel ao relato (protege H1, H2 8 e H3 7).
5. Não mexer mais no código de voz sem prova ao vivo. Rodar `/registrar` em backend, web e mobile, com a explicação da CPU no `decisoes.md` do backend.
