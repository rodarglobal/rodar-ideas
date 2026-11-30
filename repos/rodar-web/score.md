# Judge: rodar-web, 2026-11-29 23:23

Gatilho: push na main de rodar-web 7432537 por HenryFacens. Commit avaliado: 7432537.

**Nota do repo: 16 / 20** (H1+H2)

Desde o score de `033c898` (16/20, 29/11 22:46) entraram 3 commits, todos pequenos:

- `0ef62bf` (merge `d2b1bbd`): o exemplo no comentário de `formatMobileInput` (`src/features/receiver-call/model.ts`) troca um número de celular com cara de real (DDD 15) por `11900000000`. Isso fecha um risco de X6 no código atual. O número antigo continua no histórico do git (ver *Observações*).
- `7432537`: o link **Demo do app mobile** do menu da home (`HomeNav.tsx:36`) deixa de apontar para `/mobile-web`, que é pública, e passa a apontar para `/dashboard/mobile-demo` (`APP_ROUTES.mobileDemo`), que está dentro de `RequireSession` (`router.tsx:26,89`). Sem sessão, o jurado agora passa por `/login` antes de ver a demo. Foi decisão do time (`STATUS.md`, topo), e o login da Demo não pede senha. Mesmo assim, é um passo a mais no caminho que o júri vai clicar.

Não rodei `npm ci`/testes neste ciclo. O diff é de 2 linhas de JSX e 1 de comentário, sem lógica nova. O último run local completo (`033c898`) deu 171/171 testes, typecheck, lint e build ok. Em `rodar-web-beta.vercel.app`, `/home` e `/dashboard/mobile-demo` respondem 200 (o SPA sempre responde 200; o redirecionamento para `/login` acontece no cliente).

`sh scripts/check-rules.sh ../rodar-web` deu **0 FALHA e 2 RISCOS**: S5 (o README não tem o link do vídeo de até 3 min) e X6 (CPF `000.000.000-00` e `+5511999999999` em texto de validação, que são placeholders). X1, X3, X4 e X7/X8 estão OK. Falta cerca de 1 dia para 30/11 23h59.

## Alertas

- **RISCO S5 (vídeo), com menos de 25h de prazo:** `README.md:39` ainda é o comentário `<!-- Vídeo de 3 min do Hack Brasil: incluir a linha aqui antes de 30/11. -->`. O `tour.mp4` de 1 min 9 s não substitui o vídeo da submissão. É o único entregável que falta neste repo e conta para o projeto inteiro (S5/X7).
- **Atrito novo na demo (H1):** "Demo do app mobile" no menu da home agora cai em `/login` para quem não tem sessão. O jurado que clicar ali antes de "Ver a demo" encontra uma tela de login, sem saber que não precisa de senha. Isso é exatamente o que o item 7.4 pune: quem não consegue ver não pontua. O rodapé (`HomeFooter.tsx`) continua em `/mobile-web`, então os dois links da mesma demo levam a lugares diferentes. Alternativa: manter `/mobile-web` no menu, ou fazer o link passar por `DEMO_ENTRY` (que já cria a sessão) com destino em `mobile-demo`.
- **Push às 23:21 de 29/11.** Cada push a partir daqui é risco para o que o vídeo vai mostrar. Grave sobre um commit com CI verde e congele `/home`, `/demo` e `MobileWebDemoPage`.
- **Pendente do ciclo anterior:** o tour com ligação real na URL pública ainda não foi conferido depois de `e1a39f7` (a correção da barra dupla no `/cco/stream`).
- **STATUS desatualizado:** o `STATUS.md` do time diz que o link do menu está "Não commitado (29/11)". Ele já está em `7432537`. O `STATUS.md` também não cita `0ef62bf`, e as linhas de testes ainda dizem "146", quando hoje são 171. O README (linha 35) diz "156 no web". Nada marcado como **Ok** falta no código. Quem atualiza é o time, com `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | A demo pública está no ar e o botão "Ver a demo" (`/demo`) continua entrando sem login. Os fluxos que o ciclo anterior estabilizou não foram tocados: o stream do tour depois da ligação e o cartão que some no 503. O link do menu que agora exige login é um passo para trás pequeno, mas visível para o júri. Ele não derruba a nota porque o login não tem senha e o CTA principal continua direto. Não sobe a 9 porque ainda falta prova de várias execuções do tour com ligação real na URL pública e falta o vídeo de 3 min. |
| H2 | Implementação técnica | 8 | Sem mudança estrutural. Continua valendo: contrato de `/cco/estado` testado, URL do stream como função pura com teste, `useSyncExternalStore` para a disponibilidade da ligação, CI com lint, typecheck, testes, build e e2e Playwright, e integrações não triviais bem usadas (LiveKit, SSE, Google Routes). Não chega a 9 por causa do `MobileWebDemoPage.tsx` de cerca de 1.230 linhas, da falta de teste do 503 e do cache negativo, da contagem de testes do README defasada e de dois links da mesma demo apontando para rotas diferentes. |
| H3 | Impacto | avaliado no projeto | Sem nota. |
| H4 | Comunicação | avaliado no projeto | Sem nota. O vídeo de 3 min ainda não está no README. |
| | **Total do repo** | **16/20** | Igual ao anterior. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Primeiro commit em 22/11/2026 |
| X2 | Nenhum código privado anterior ao evento | OK | O README declara a origem no UNMUTE by Agora, de 21 e 22/11, nos mesmos repos |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | O código atual só tem placeholders. `0ef62bf` tirou um celular com cara de real de um comentário, mas ele segue no histórico do git. Não aparece na demo |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | Seção "O que é simulado" (linha 304) |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP do backend |
| S4 | Link de demo HTTPS no README | OK | `rodar-web-beta.vercel.app/home` e `/demo` |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente (linha 39) |

## Maior retorno

1. **Gravar o vídeo de até 3 min e pôr o link na linha 39 do README.** Abra com "Seu caminhão ficou 11h40 na doca", entre por `/demo`, mostre a ligação real e o AvisAI repetindo a doca e termine com a estadia em R$. Isso fecha o RISCO S5. **H1 8→9 = +1**, e é o que mais pesa no H4 do projeto.
2. **Tirar o login do caminho do link "Demo do app mobile"**: voltar para `/mobile-web` ou entrar pelo `DEMO_ENTRY` com destino na demo mobile. É uma linha, sem risco. **Evita H1 8→7 (−1)** se o jurado clicar no menu e parar no login.
3. **Fazer 3 tours completos com ligação real na URL pública antes de gravar e registrar o resultado com `/registrar`.** Prova que `e1a39f7` resolveu o travamento em produção. **Evita H1 8→7 (−1)** e sustenta o 9 do item 1.

## Observações

- O celular removido em `0ef62bf` continua visível no histórico público do repo. Se for de alguém do time, é dado da própria pessoa e não aparece na demo, então não configura X6. Se for de terceiro, avalie, mas **não reescreva o histórico**: a regra 4 do projeto proíbe, e isso apagaria os trailers do roadmap.
- O assunto dos merges (`merge: ...`) não segue o formato convencional. Não afeta a nota.
- A partir de 01/12 e até 12/12, nenhum commit neste repo (X8).
