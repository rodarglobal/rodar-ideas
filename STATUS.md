# Status do projeto

_Gerado pelo `/judge projeto` (CI). Não editar à mão; corrija o `repos/<repo>/STATUS.md` e deixe o judge refazer este._

**Nota do projeto: 24 / 40** (final exige 20) · último relatório: [`docs/report/judge-20261129-2040.md`](docs/report/judge-20261129-2040.md) · prazo: 30/11/2026 23h59 (UTC-3) · faltam 1d3h

**Alertas:**
- O vídeo de 3 min não existe (X7/S5), e faltam 27 horas. Sem ele, o projeto é desclassificado.
- A voz da demo pública ficou muda em 29/11 (crédito do LiveKit Inference esgotado). A reserva GPT realtime (`091fa5b`) ainda não estava no ar às 20h41 (`/health` em `bd28856`), e a causa continua aberta: `/demo/tour` não tem teto global, e o IP vem de `X-Forwarded-For[0]`.
- A reserva usa a mesma `LLM_API_KEY` do texto. O próximo esgotamento derruba voz e texto juntos, durante 12 dias sem poder fazer commit. Ponham alarme de gasto hoje.
- `/demo/ligar` está em produção, a um clique de `/demo` sem login, liga para qualquer celular BR e expõe a fala de quem atende em leitura aberta. RISCO X6 alto.
- Nenhum tour nem ligação real provados contra a AWS em `evidence/`.

| Repositório | Nota do repo | O que bloqueia | Detalhe |
|---|---|---|---|
| rodar-backend | 16/20 (`091fa5b`) | Reserva de voz com testes, mas não deployada na hora do judge. Sem teto global, IP falsificável, limitador em memória, transcrição aberta. Dependência de módulo privado do SDK e versões sem fixar. README sem OpenAI Realtime e Twilio SIP nos serviços externos. Falta o vídeo | [STATUS](repos/rodar-backend/STATUS.md) · [decisões](repos/rodar-backend/decisoes.md) · [nota](repos/rodar-backend/score.md) |
| rodar-web | 15/20 (`8f687f7`) | 163/163 testes e seção Fontes. Faltam o teste de contrato de `/cco/estado` e o cache negativo da Routes API. README se contradiz (l.313 "sem SIP"; l.184 e 281 "Agora RTC"). Falta o vídeo | [STATUS](repos/rodar-web/STATUS.md) · [decisões](repos/rodar-web/decisoes.md) · [nota](repos/rodar-web/score.md) |
| rodar-mobile | 14/20 (judge projeto, em `97a5802`) | O e2e de voz real foi só local. `.idea/` e `.pyc` versionados. Falta o vídeo | [STATUS](repos/rodar-mobile/STATUS.md) · [decisões](repos/rodar-mobile/decisoes.md) · [nota](repos/rodar-mobile/score.md) |
| rodar-keycloak | 10/20 (estimativa do judge projeto) | O mobile usa o keycloak só atrás de flag. Faltam os links de demo e de vídeo e as seções de dependências e de terceiros. Recomendação: não submeter | [repo](https://github.com/rodarglobal/rodar-keycloak) |

## Falta para o projeto inteiro

1. Vídeo de até 3 min sobre as URLs públicas, com o link no painel e nos READMEs (X7/S5; H4 3→6 = +3). Se a voz em produção falhar na gravação, usem a voz real no Galaxy A15 e digam isso no vídeo.
2. Conferir a voz no ar com `091fa5b` (tour completo em aba anônima, `sha` e modelo em `evidence/`) e fechar a causa do esgotamento: teto global de sessões, IP do `CloudFront-Viewer-Address`, versões fixas, alarme de gasto (H1 7→8 = +1; evita 7→5).
3. Blindar `/demo/ligar` ou deixar o trunk vazio em produção (503) e esconder o cartão; nada de `FALA_RECEBEDOR` da Demo em leitura aberta (X6 RISCO→OK; H2 7→8 = +1).
4. Corrigir as declarações dos READMEs: backend (serviços externos com OpenAI Realtime e Twilio SIP, l.36, `/demo/*` em simulado) e web (l.184, 281 e 313).
5. Documentar no `infra/README.md` como desligar tour, ligação e reserva só pela configuração durante o congelamento (01/12 a 12/12), e rodar `/registrar` nos três repos.
