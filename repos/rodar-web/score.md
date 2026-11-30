# Judge: rodar-web, 2026-11-30 19:44

Gatilho: push na main de rodar-web 620ee7e por HenryFacens. Commit avaliado: 620ee7e.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`17c8489`, 16/20, 30/11 18:53), entraram três merges:

- `e59ee46` (merge `4b54c66`), só no README: a mesma tabela de repositórios nos quatro READMEs. A linha do `rodar-keycloak` encolheu para "não testado em produção, só faltou ligar no backend". Ela deixou de dizer "roda só localmente" e "não está ligado à demo".
- `06e2d7d` (merge `fddc7aa`), só no README: a frase de apresentação da submissão entra em *Para o júri*. O texto sobre o número do visitante fica mais preciso ("a fala nessa ligação da demo não é gravada nem transcrita"). Os relatos de campo agora dizem "ainda sem piloto", e o total de testes passa a 841 (186 no web).
- `b41fd47` (merge `620ee7e`), código: versão em texto da landing. `src/features/home/staticContent.ts` (172 linhas) monta blocos a partir dos mesmos locales da home. Um plugin de build em `vite.config.ts` injeta esse HTML escondido (`clip-path:inset(50%)`) dentro do `#root`, onde o React o substitui ao montar, e publica `/llms.txt`. O plugin falha o build se o `#root` sumir ou se o conteúdo não for gerado. Há 2 testes novos em `tests/home.test.mjs`: sem `{{marcador}}` sobrando, todas as fontes com link, R$ 525, 11h40, Sorocaba/Itu e nenhum `<script>`.

**Conferido agora (19:44):**

- `npm ci`, `npm test` **186/186**, `npm run lint` limpo e `npm run build` ok. O build só avisa que há chunk acima de 500 kB.
- Em produção, `/home`, `/dashboard`, `/dashboard/mobile-demo`, `/mobile-web` e `/llms.txt` responderam 200. O HTML publicado de `/dashboard` já traz `id="rodar-texto"`, ou seja, o deploy está em dia com a main.
- O `/health` do backend responde `ok`, `banco_ok`, `livekit_configurada`, `twilio_configurado`, `sip_configurado` e `demo_ligacao` true, no sha `03f5f28`. Isso mostra configuração, não saldo de crédito de voz.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 2 RISCOS.**

- X1, X3 e X4: OK. O repo é público, não é fork, foi criado em 22/11 e tem LICENSE. O primeiro commit é de 22/11/2026 04:22.
- S4/S5: o script marca OK em execução, dependências, demo HTTPS, vídeo, simulado e terceiros. **Para o vídeo, é falso positivo** (ver *Alertas*).
- X6: nenhum `.env` nem credencial. O RISCO vem de `docs/RODAR-telas/.../index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`, que são placeholders E.164 (`+5511999999999`) em mensagens de validação, ou seja, fictícios.
- X7/X8: a main está em dia com o remote. **RISCO de prazo:** faltam 4h15m.

## Alertas

- **RISCO S5/X7: faltam 4h15m e o vídeo de 3 min continua sem link.** O comentário `<!-- Vídeo de apresentação (YouTube): incluir a linha aqui. -->` está agora em `README.md:47`. Os `tour.mp4` de 1 min não são o vídeo da submissão. Este é o README de entrada, então o link precisa estar aqui antes das 23h59.
- **A voz continua sendo o primeiro clique recomendado, e o saldo não está confirmado.** *Comece por aqui*, e agora também o `/llms.txt`, mandam o jurado para "Começar com voz". O `STATUS.md` registra os dois provedores sem crédito, e não há registro de recarga. Se a voz falhar, o jurado vê `rodar.voz_indisponivel` logo na entrada: **H1 8→7**.
- **A declaração do Keycloak ficou mais fraca.** "Só faltou ligar no backend" soa como quase pronto, e a versão anterior ("roda só localmente, não está ligado à demo") era mais honesta. Ainda diz "não testado em produção", então a regra de declarar continua atendida. Mas a linha segue na primeira tabela que o jurado lê, contra a recomendação do score anterior.
- **STATUS desatualizado:** `repos/rodar-web/STATUS.md:3` está com o commit verificado `17c8489` e não registra `b41fd47` (versão em texto, `/llms.txt`, 186 testes). As linhas 84 e 151 ainda dizem que a demo publicada "roda no modo Demo" e não citam o seletor LIVE. Quem corrige é o time, com `/registrar rodar-web`.

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Os 5 endereços públicos deram 200 e o deploy reflete a main. O comportamento das telas não mudou desde `5a27acd`: entrada sem login, R$ 525 no primeiro segundo, OCOREN com erros tratados e aviso quando falta voz. A versão em texto garante que quem abrir o HTML sem JS veja conteúdo. Não sobe para 9: o vídeo de 3 min não existe, não há tour completo com ligação real registrado na URL pública e o saldo de voz não está confirmado. |
| H2 | Implementação técnica | 8 | O plugin de build é pequeno e falha alto: quebra o build se o `#root` sumir. Reaproveita os locales da página, então não duplica texto, e está coberto por teste. A CI roda lint, typecheck, 186 testes, build e e2e com Playwright. LiveKit, SSE, Google Routes e EDI continuam bem usados. Não chega a 9: `MobileWebDemoPage.tsx` tem cerca de 1.200 linhas, o OCOREN não tem teste contra o backend real, há chunk acima de 500 kB e `HomeField` não tem teste de componente. |
| H3 | Impacto | avaliado no projeto | Sem nota aqui. "Ainda sem piloto" nos relatos de campo é honesto e protege a credibilidade. |
| H4 | Comunicação | avaliado no projeto | Sem nota aqui. O que conta é o vídeo, que ainda falta. |
| | **Total do repo** | **16/20** | Igual ao anterior. O commit de código é bom, mas é periférico para o júri humano. |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Repo público, criado depois de 04/11 21h | OK | Criado em 22/11/2026, primeiro commit às 04:22 |
| X2 | Nenhum código privado anterior ao evento | OK (com ressalva) | `README.md:408` diz que o projeto começou como AvisAI em 21–22/11/2026, depois da abertura |
| X3 | Licença | OK | MIT |
| X4 | Público até 15/12 | OK | Público e não é fork |
| X6 | Sem dado pessoal real | OK (com ressalva) | Os achados são placeholders E.164. O mascaramento do número do visitante é do backend e não foi verificado aqui |
| — | Segredo no git | OK | Só o `.env.example` |
| — | Mocks declarados no README | OK | *O que é simulado*, login simulado e Keycloak como protótipo (ver alerta sobre o texto) |
| — | Terceiros declarados | OK | Google Maps, Routes API, OSRM/OSM, LiveKit e SIP/Twilio |
| S4 | Link de demo HTTPS no README | OK | Os 5 links da Vercel deram 200, e o backend `/health` está ok |
| S5 | Link do vídeo de até 3 min no README | **RISCO** | Ausente. `README.md:47` é um comentário HTML |

## Maior retorno

1. **Gravar o vídeo de até 3 min sobre a produção atual, publicar no YouTube sem login e trocar o comentário de `README.md:47` pelo link.** Esse deve ser o último push deste repo, antes das 23h59. Abram com a frase de apresentação (caminhão parado de graça), entrem por `/dashboard/mobile-demo`, mostrem o aviso ao recebedor e terminem nos R$ 525 e no OCOREN. Se a voz estiver sem crédito, gravem em **Só texto** e encaixem a gravação de voz que já existe. Isso fecha S5/X7. **H1 8→9 = +1**, além de ser o maior peso do H4 do projeto.
2. **Confirmar agora o saldo de voz e telefonia e fazer um tour completo com "Começar com voz" na URL pública.** Se não der para garantir o crédito até o fim da avaliação, na mesma edição do item 1, troquem em *Comece por aqui* (e em `staticContent`/locale do `/llms.txt`) a recomendação para começar por **Só texto**, que funciona sem crédito. Isso **evita H1 8→7 (−1)**.
3. **Na mesma edição, voltar o texto do Keycloak para "roda só localmente, não ligado à demo" e tirar a linha da primeira tabela.** Ela pode ficar em *Repositórios* e no rodapé. Não muda pontos do repo, mas **evita −1 de percepção de incompleto em H1/H4 do projeto** e mantém a declaração inequívoca.

## Observações

- A versão em texto é tecnicamente limpa e útil para acessibilidade e SEO. Mas `staticContent`, `vite.config.ts` e o `/llms.txt` dizem que ela é "para robôs avaliadores". Um jurado humano que ler isso pode achar que o time otimizou para o avaliador automático, não para o usuário. O conteúdo é o mesmo da página, então não é cloaking. Se houver tempo no último push, troquem a frase por "para leitores sem JavaScript e buscadores". Nada disso afeta a nota.
- Não criem mais nenhum commit deste tipo (documentação ou SEO) antes do vídeo. Cada push agora é um risco a mais de quebrar o deploy a poucas horas do prazo.
- Entre 01/12 e 12/12, nenhum commit neste repo (X8). Mantenham a Vercel e o backend no ar e acompanhem o saldo dos provedores de voz, porque é o único ponto que pode quebrar sem commit.
