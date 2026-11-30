# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão. Para corrigir, atualize o `repos/<repo>/STATUS.md` e deixe o judge refazer este arquivo._

**Nota do projeto: 25 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261130-0939.md`](docs/report/judge-20261130-0939.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam cerca de 14h20

**Alertas:**
- O vídeo de 3 min não existe (X7/S5). Sem ele, o projeto é desclassificado.
- A voz ao vivo segue sem prova. O `957486d` já está no ar (`/health`), mas ninguém fez uma sessão real nele, nem confirmou o saldo de voz ou os 2048/4096 do `voice-agent`. H1 fica em 6.
- `/demo/ligar` liga para qualquer celular BR sem login real, e a voz de quem atende vai à OpenAI sem declaração (RISCO X6 alto). O teto de gasto e o trunk restrito têm de vir junto com qualquer recarga.
- O web mudou o que o vídeo mostra (cena de abertura, entrada sem login, OCOREN). Gravem sobre `5a27acd` e não mexam mais nas telas.
- O README do backend se contradiz sobre o modelo de voz (Gemini Live ou GPT-Live). O STATUS de backend, web e mobile está atrás da HEAD.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`957486d`, no ar) | Falta uma sessão de voz real em `957486d` com evidência, com o saldo e os 2048/4096 confirmados. O README precisa de um só modelo de voz, de OpenAI e SIP em "Serviços externos", de `/demo/*` em "Simulado" e do link do vídeo. Pesam o filtro de log, as tasks sem referência e o IP falsificável | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 16/20 (`5a27acd`) | Falta o link do vídeo (l.39). O OCOREN no modo API não foi conferido contra o backend. Não há tour com ligação real registrado depois de `036e843`. O login do menu e o cartão "Em campo" já foram resolvidos | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real só rodou localmente, e `.idea/` e `.pyc` estão versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile só usa o keycloak atrás de uma flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre `5a27acd`, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Abram com o caminhão parado na doca ("11h40 em média, até 10 dias no pior relato de Itu"). Mostrem o painel com os R$ 525 e a ligação ("Doca 1 daqui 20 minutos"), e fechem no OCOREN como prova da espera.
2. Provar a voz em `957486d` sem commit: conferir 2048/4096 no `voice-agent`, garantir saldo com alarme e teto, fazer um tour com ligação real e registrar em `evidence/` com o `sha` (H1 6→8 = +2).
3. No mesmo passo da recarga, fechar o `/demo/ligar` pela configuração, com trunk restrito ou teto global (X6 RISCO→OK; protege a demo de 01/12 a 12/12).
4. Depois do vídeo e antes das 23h59, um único commit de documentação por repo, e depois parar. Esse commit leva o link do vídeo, um só modelo de voz no README do backend, OpenAI e SIP em "Serviços externos" e `/demo/*` em "Simulado". Protege H2 8 e H3 8.
5. Não mexer mais no código de voz nem nas telas do web sem prova ao vivo. Rodar `/registrar` em backend, web e mobile.
