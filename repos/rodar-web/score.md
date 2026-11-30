# Judge: rodar-web, 2026-11-30 20:02

Gatilho: push na main de rodar-web b06a1a6 por L0G1C06. Commit avaliado: b06a1a6.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`620ee7e`, 16/20, 30/11 19:44), entraram dois commits:

- `f469a41` (merge `09380ad`), código pequeno: a versão em texto (`/llms.txt` e o bloco escondido no HTML) agora mostra a conta 6h40 → R$ 525 com a fração de hora, diz que o texto aparece em qualquer endereço e inclui o link do `/mobile-web`. Mexe em `src/assets/locales/home.ts` e `staticContent.ts` e acrescenta 2 asserções em `tests/home.test.mjs`. A landing no navegador não muda.
- `b06a1a6`, só no README: **o link do vídeo entra.** O comentário reservado em `README.md:47` virou uma linha da tabela *Comece por aqui*: `https://youtu.be/1K5iVs-vpV0`, descrita como "Explicação do projeto RODAR".

**Conferido agora (20:02):**

- `npm ci`, `npm test` **186/186**, `npm run lint` limpo (183 arquivos) e `npm run build` ok. O build só avisa que há chunk acima de 500 kB.
- Em produção, `/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` responderam 200. O `/llms.txt` publicado já tem o link do `/mobile-web`, então o deploy está em dia com `f469a41`.
- O `/health` do backend responde `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado` e `demo_ligacao` true, no sha `c659e1a`. Isso mostra configuração, não saldo de crédito de voz.
- O oEmbed do YouTube responde 200 para o vídeo, título "hackbrasil 2026 v3 legendado". Isso indica que o vídeo é público ou não listado e que abre sem login. **A duração e o conteúdo não foram conferidos**: a página não devolveu `lengthSeconds` para um cliente sem navegador.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 2 RISCOS.**

- X1, X3 e X4: OK. O repo é público, não é fork, foi criado em 22/11 e tem LICENSE. O primeiro commit é de 22/11/2026 04:22.
- S4/S5: OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros. Agora o link do vídeo é real, não falso positivo.
- X6: nenhum `.env` nem credencial. O RISCO vem de `docs/RODAR-telas/.../index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`, que são placeholders E.164 (`+5511999999999`) em mensagens de validação, ou seja, fictícios.
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 3h57m.

## Alertas

- **Precisa de humano (S5): falta confirmar que o vídeo tem no máximo 3 min e mostra o produto funcionando.** O link abre sem login, segundo o oEmbed, mas a duração não foi lida. Se passar de 3:00, isso pesa em S5 e em H4 do projeto. Abram em aba anônima e conferam a duração antes das 23h59.
- **A voz continua sendo o primeiro clique recomendado, e o saldo não está confirmado.** `README.md:42` e o `/llms.txt` mandam o jurado para "Começar com voz". O `STATUS.md` registra os dois provedores sem crédito, e não há registro de recarga. O `/health` só prova configuração. Se a voz falhar, o jurado vê o aviso `rodar.voz_indisponivel` logo na entrada: **H1 8→7**.
- **O vídeo só aparece em *Comece por aqui*.** A tabela *Para o júri* (`README.md:56`, *Ver sem instalar nada*) ainda aponta só para os tours de 1 min. Um jurado que pular direto para essa seção pode achar que o `tour.mp4` de 1 min é o vídeo da submissão. A descrição "Explicação do projeto RODAR" também não diz a duração nem que é o vídeo oficial.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` está com o commit verificado `09380ad` e a linha do `d8041b4` ainda diz "**Falta:** o link do vídeo no YouTube". O link entrou em `b06a1a6`. Quem corrige é o time, com `/registrar rodar-web`.
- A linha do Keycloak (`README.md:44`) segue como "protótipo pendente ... ainda não testado em produção". A declaração é suficiente, então não é RISCO.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Os 5 endereços públicos deram 200 e o deploy reflete a main. As telas não mudaram desde `5a27acd`: entrada sem login, R$ 525 no primeiro segundo, OCOREN com erros tratados e aviso quando falta voz. Agora há link de vídeo para quem não abrir a demo. Não sobe para 9 porque não vi o vídeo nem a duração, porque não há registro de tour completo com ligação real na URL pública e porque o saldo de voz, que é o primeiro clique recomendado, não está confirmado. |
| H2 | Implementação técnica | 8 | `f469a41` é uma mudança pequena, testada e que segue o padrão: os textos saem dos mesmos locales, e o plugin de build falha alto. A CI roda lint, typecheck, 186 testes, build e e2e com Playwright. LiveKit, SSE, Google Routes e EDI continuam bem usados. Não chega a 9: `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o OCOREN não tem teste contra o backend real, há chunk acima de 500 kB e `HomeField` não tem teste de componente. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O vídeo existe, mas o conteúdo e a duração precisam de humano. |
| | **Total do repo** | **16/20** | Igual ao anterior. Para o repo, o vídeo fecha um entregável, mas não muda o que o código faz. Para o projeto (S5/X7 e H4), muda muito. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Criado em 22/11/2026, primeiro commit às 04:22 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | O README diz que o projeto começou como AvisAI em 21–22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados são placeholders E.164. O mascaramento do número do visitante é do backend e não foi verificado aqui |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | *O que é simulado*, login simulado e Keycloak como protótipo |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Os 5 links da Vercel deram 200, e o backend `/health` está ok |
| S5 | Link do vídeo de até 3 min no README | OK no link; duração **precisa de humano** | `README.md:47` aponta `youtu.be/1K5iVs-vpV0`, que abre sem login (oEmbed 200). A duração e o conteúdo não foram conferidos |

## Maior retorno

1. **Conferir agora, em aba anônima, que o vídeo tem no máximo 3:00, mostra o produto funcionando e é o mesmo link do painel do Hack Brasil.** Se passar de 3 min, cortem e republiquem antes das 23h59, e então troquem o link. Isso **evita perder S5/X7** e protege o H4 do projeto. Para este repo, **H1 8→9 = +1** fica possível só se o vídeo mostrar o tour completo funcionando.
2. **Confirmar o saldo de voz e telefonia com um tour completo em "Começar com voz" na URL pública.** Se não der para garantir crédito durante toda a avaliação, troquem a recomendação de `README.md:42` (e do locale do `/llms.txt`) para começar por **Só texto**, que funciona sem crédito. Isso **evita H1 8→7 (−1)**.
3. **No mesmo push final, se houver, levar o link do YouTube para a linha *Ver sem instalar nada* (`README.md:56`) e descrever "vídeo da submissão, X min".** Assim nenhum jurado confunde o vídeo com o `tour.mp4` de 1 min. Não muda pontos do repo, mas **evita −1 de percepção em H4 do projeto**. Façam um único push, só de README, e só se o item 1 não exigir mudança.

## Observações

- O título público do vídeo é "hackbrasil 2026 v3 legendado". Funciona, mas um título como "RODAR: caminhão parado na doca, avisado antes" vende melhor para quem vê só a miniatura. Dá para mudar no YouTube sem commit, e o link continua o mesmo.
- Não façam mais nenhum commit de documentação ou SEO além do item 3. Cada push a menos de 4h do prazo é mais um risco de quebrar o deploy.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). Mantenham a Vercel, o backend e o vídeo no ar, e acompanhem o saldo dos provedores de voz, porque é o único ponto que pode quebrar sem commit.
