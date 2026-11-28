# Judge: rodar-web, 2026-11-28 20:55

Gatilho: push na main de rodar-web 7421afa por lucaslco1. Commit avaliado: 7421afa.

**Nota do repo: 15 / 20** (H1+H2)

Desde o score de `70a2414` (14/20, 28/11 11:29) entraram 10 commits, 44 arquivos, +1523/−727. Os que mudam a nota:

- `72ee3cd` test(e2e): o smoke agora espera `/dashboard/mobile-demo` depois do login e entra no painel pela aba "Monitoramento". **Fecha o alerta principal do score anterior** (CI vermelha). Verifiquei por leitura; o Chromium do Playwright não está no runner.
- `e284908` fix(operador): o fallback RTC do operador voltou a funcionar, agora por LiveKit (`livekit_tocando`, `url/room/identity/token`), e o `agora-rtc-sdk-ng` foi removido do `package.json`. O fixture de `tests/api-client.test.mjs` acompanhou a mudança.
- `e2095ad` feat(demo): a voz ao vivo comanda o celular simulado (`demoBridge.ts`, com teste) e existe uma **ligação real ao celular do visitante**, que faz o papel do recebedor (`POST /demo/ligar`, aceite obrigatório, número mascarado na volta, limite por número, IP e dia no backend).
- `4ea4fe4` feat(demo): tour guiado pela voz do AvisAI (`tourVoice.ts`). O número é extraído da transcrição (`extractBrazilianMobile`, com 6 testes) e o cartão do tour não pula mais.
- `82cb314` + `50a24b8` feat(home/rotas): a primeira tela da home diz o problema em uma frase ("Seu caminhão ficou 11h40 na doca. Agora isso tem registro."), com um registro de viagem de exemplo (dados fictícios, `LANDING_EXAMPLE`). `/` e as rotas desconhecidas abrem a home, e `/demo` entra direto, sem tela de login. Os dois novos testes do smoke e2e cobrem isso.

Rodei localmente em `7421afa`, depois de `npm ci`. `npm run typecheck` não deu erros. `npm run lint` checou 177 arquivos sem aviso. `npm test` passou **160/160** (eram 146). `npm run build` passou, com o aviso de chunk acima de 500 kB de sempre. Não rodei o e2e (sem Chromium) e não consegui ler os check runs (o `gh` está sem token no runner). Em `rodar-web-beta.vercel.app`, `/`, `/home`, `/demo`, `/login`, `/dashboard` e `/dashboard/mobile-demo` respondem 200. O bundle publicado aponta para um backend em CloudFront, cujo `/health` responde 200.

`sh scripts/check-rules.sh ../rodar-web`: **0 FALHA, 2 RISCOS**. São o S5 (README sem o link do vídeo de até 3 min) e o X6 (possíveis CPF e telefone, que são placeholders, ver abaixo). X1, X3, X4 e X7/X8 estão OK. Faltam 2d3h para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo):** o README continua sem o vídeo de até 3 min. A linha 39 ainda é `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O `tour.mp4` de 1 min 9 s (linhas 22-23 e 33) é gravado em Demo, com voz e telefonia simuladas. Não substitui o vídeo de submissão. É o único item de submissão pendente neste repo e pesa no projeto inteiro (S5/X7).
- **O botão "Receba a ligação do agente" está na demo pública e pode falhar na mão do júri.** O `README.md:249` diz que ele "precisa do trunk SIP configurado no backend". O `STATUS.md` do time diz que, na AWS, a ligação "ainda dá 'não disponível' (sem trunk SIP)". O front trata o erro (`unavailable` em `realCall.ts`), mas um jurado que digita o próprio número e não recebe nada tira ponto de H1. Ou o trunk fica configurado e testado antes de 30/11, ou o cartão some quando o backend devolver 503. Também vale escrever no próprio cartão que a ligação depende da telefonia.
- **O README se contradiz sobre voz e telefonia.** A linha 313 ("Ligações: resultado e transcrição são texto simulado, sem áudio, SIP ou chamada telefônica") contradiz as linhas 247-249 (tour por voz e ligação real). As linhas 184 e 281 ainda dizem que o operador atende "via Agora RTC", mas `e284908` trocou isso por LiveKit e removeu o SDK da Agora. O júri lê o README, e "o que é simulado" precisa estar certo (é a declaração exigida pelas regras).
- **O cache negativo da Routes API continua aberto (terceiro score seguido).** Em `src/features/fleet/components/FleetMap.tsx:123`, o `.catch(() => { mapRes.snapping.delete(trip.id); })` não guarda a falha, e a próxima atualização chama `computeRoutes` de novo. Isso contradiz a regra "nunca por tick" do README. Só afeta o modo API.
- **O teste de contrato de `/cco/estado` ainda não existe.** Os fixtures novos cobrem `requestDemoCall` e o canal LiveKit do operador, e isso é progresso. Mas nenhum fixture de `/cco/estado` com os motivos `aproximacao`, `cco_sem_resposta` e `atraso` passa por `isCall` e `projectSnapshot`.
- **X6 (registro):** a ligação real processa o celular do próprio visitante, com aceite explícito e número mascarado na resposta. Não é dado de terceiro exposto na demo: **OK**. `docs/RODAR-telas/.../04-trip-dispatch-cadastro/index.html:79` (CPF zerado) e `src/assets/locales/dispatch.ts:62,216,292,446` (`+5511999999999`) são placeholders: **OK**.
- **STATUS desatualizado:** o `STATUS.md` do time para em `4ea4fe4`. Não cita `82cb314` nem `50a24b8` (home nova, `/` → `/home`, entrada direta por `/demo`). A linha de qualidade ainda diz "146 testes", e são 160. Nada marcado **Ok** falta no código. Cabe ao time rodar `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Demo pública no ar (6 rotas em 200) e backend publicado respondendo. Typecheck, lint, 160 testes e build passam. Para um jurado que não instala nada, este é o melhor estado até agora. A home explica a doca em uma frase, "Ver a demo" entra sem login, e há voz real opcional (tour narrado e celular simulado comandado pelo agente). Não sobe a 9 por três motivos: o vídeo de 3 min não existe, a ligação real exposta na demo pública depende de um trunk SIP que, pelo próprio STATUS, não está configurado, e a ligação real ao recebedor e o tour por voz com número dito estão marcados como "não conferido". |
| H2 | Implementação técnica | 7 | Volta a 7 porque o smoke e2e foi corrigido e ampliado (3 cenários, incluindo `/` e `/demo`). A troca Agora→LiveKit foi limpa: o SDK sem uso saiu, o fixture e o cliente foram atualizados. As features novas têm teste (`receiver-call`, `demo-bridge`, `requestDemoCall`), e a ligação real tem aceite, validação de E.164 no cliente e limite no servidor. Não passa de 7: o contrato de `/cco/estado` e o cache negativo da Routes API seguem abertos, `MobileWebDemoPage.tsx` cresceu mais 300 linhas, e o README tem declarações desatualizadas (Agora RTC, "sem SIP"). |
| H3 | Impacto | avaliado no projeto | Sem nota. A primeira tela agora põe o número da dor (11h40 de espera média em CD, IER 2025) e a estadia calculada antes de qualquer clique. Para um júri sem gente de logística, é o ganho mais claro deste ciclo. |
| H4 | Comunicação | avaliado no projeto | Sem nota. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **15/20** | Sobe 1 em relação ao anterior: a CI deve estar verde de novo, há testes novos e a entrada da demo ficou melhor para o júri. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK | O README declara a origem no UNMUTE by Agora (21 e 22/11, mesmos repos) |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork (check-rules) |
| X6 | Sem dado pessoal real | OK | Placeholders. A ligação real usa só o número do próprio visitante, com aceite, e devolve o número mascarado |
| — | Segredo no git | OK | Só o `.env.example`, sem valores sensíveis |
| — | Mocks declarados no README | OK, com ressalva | A seção "O que é simulado" existe, mas a linha 313 ("sem SIP ou chamada telefônica") ficou desatualizada |
| — | Terceiros declarados | OK, com ressalva | Google Maps, Routes API, OSRM/OSM e LiveKit estão declarados. As linhas 184 e 281 ainda citam Agora RTC, que saiu do código |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home` e o link direto `/demo` |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente: a linha 39 ainda é o comentário-lembrete |

## Maior retorno

1. **Gravar o vídeo de até 3 min e pôr o link no README, no lugar da linha 39.** Abra com a frase da home, siga com `/demo`, a voz real comandando o celular e o aviso ao recebedor, e termine com a estadia calculada. Fecha o RISCO S5. **H1 8→9 = +1**, e é o que mais pesa no H4 do projeto.
2. **Deixar a ligação real à prova do júri.** Configure e teste o trunk SIP na AWS até 30/11, ou esconda o cartão "Receba a ligação do agente" quando `/demo/ligar` devolver 503. Corrija no mesmo commit as linhas 184, 281 e 313 do README (LiveKit no lugar de Agora RTC; a ligação real como opção do modo com backend). Protege o H1 8 contra um clique que não toca e tira a contradição que o júri lê. **Evita H1 8→7 (−1).**
3. **Teste de contrato de `/cco/estado` e cache negativo da Routes API.** Crie um fixture com os motivos `aproximacao`, `cco_sem_resposta` e `atraso` e com `dados.canal`, passando por `isCall` e `projectSnapshot`. Em `FleetMap.tsx:123`, faça `mapRes.snapped.set(trip.id, base)` no `catch`. **H2 7→8 = +1.**

## Observações

- A mensagem de `4a8e976` ("nav: ...") e a do merge `7421afa` não seguem o formato convencional do `/commit`. Isso não muda a nota, mas o roadmap gerado depende dos trailers. O merge com merge commit está certo (sem squash).
- O ritmo continua alto: 10 commits em 9 horas, mexendo em rotas, home e na tela que mais vai aparecer no vídeo. Congele `/home`, `/demo` e `MobileWebDemoPage` assim que o vídeo for gravado, e faça o último push com a CI verde conferida no Actions, com folga antes de 30/11 23h59.
- A ligação real tem custo por chamada e está numa URL pública. O limite por número, IP e dia fica no backend. Vale conferir esse teto antes de divulgar o link no painel do Hack Brasil.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). Tudo o que está acima precisa entrar até 30/11 23h59.
