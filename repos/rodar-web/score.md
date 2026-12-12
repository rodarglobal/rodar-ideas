# Judge: rodar-web, 2026-12-12 14:07

Gatilho: push na main de rodar-web 65c091c por HenryFacens. Commit avaliado: 65c091c.

**Nota do repo: 16 / 20** (H1+H2)

Desde o último score (`58262ce`, 16/20, 13:55) entrou um commit, de 12/12 às 14:07, dentro da janela da final:

- **`65c091c`** mexe em 3 arquivos (+12/−11), só no texto, sem código novo: `README.md`, `evidence/validacao-campo.md` e `src/assets/locales/home.ts` (pt e en).
- A frase "ainda não há piloto" sai de cena. No lugar entra: "o dono da Tquiper Equipamentos e Locações assinou uma carta de intenção para um piloto de 4 semanas com 5 veículos". A ressalva muda para "ainda sem cliente pagante" e "o piloto ainda não começou".
- O código e os testes não mudaram. A mudança toca H3/V3 (tração), não H1/H2. Por isso a nota do repo segue em 16/20.

**Conferido agora (14:07):**

- `npm test`: **188/188**. Biome limpo nos 183 arquivos.
- `grep` por "sem piloto", "não há piloto" e "no pilot" em `src/`, README e `evidence/`: zero ocorrências. Pt e en estão coerentes entre si.
- Não deu para conferir a produção, porque o runner não tem acesso à rede. Ninguém confirmou que `/home` e `/llms.txt` já servem o `65c091c`.

**Saída de `sh scripts/check-rules.sh ../rodar-web`: 0 FALHA e 1 RISCO.**

- OK: X1 (primeiro commit em 22/11/2026), X3 (LICENSE) e X4 (repo público, não é fork). S4/S5 também OK: execução, dependências, demo HTTPS, vídeo, simulado e terceiros.
- Main em dia. A submissão foi encerrada e o congelamento terminou.
- **RISCO em X6:** o script marcou `docs/RODAR-telas/dashboard/04-trip-dispatch-cadastro/index.html:79` e `src/assets/locales/dispatch.ts:62,216,292,446`. São exemplos de formato E.164 (`+5511999999999`), não dado real. Mesmo status de antes.

## Alertas

- **X6 na carta de intenção: OK.** O texto cita só a empresa (pessoa jurídica) e o papel de quem assinou ("dono"). Não há nome de pessoa, CPF, telefone nem e-mail. O arquivo da carta não está no repo.
- **A carta não tem prova nem autorização de citação no repo (RISCO de credibilidade, não eliminatório).**
  - A Heineken tem "autorizou a citação por escrito". A Tquiper não tem nada parecido.
  - A linha 8 de `evidence/validacao-campo.md` só diz "dez/2026", sem dia, e não há anexo nem trecho da carta.
  - É a primeira afirmação de tração além da validação do problema, e o júri não consegue conferir. Se a carta não puder ser mostrada, a afirmação vira "dado apresentado como real sem fonte".
- **Contradição interna (custa 1 ponto em V3 se for para o deck).**
  - O subtítulo da seção (`home.ts:178`, en `:536`) e a linha 3 de `validacao-campo.md` continuam dizendo "ouvimos **quatro** pontos da cadeia". Com a Tquiper, a lista tem um quinto ator, que é um cliente em potencial.
  - "Próximo passo" (`validacao-campo.md`) ainda propõe o piloto aos dois recebedores. Não cita a data de início nem as metas do piloto com a Tquiper.
- **Enquadramento do primeiro cliente.**
  - A "Tquiper Equipamentos e Locações" tem 5 veículos e não se apresenta como transportadora. O público-alvo do site é frota de 40 a 50 caminhões, e o SOM é de 20 clientes × 50.
  - O júri de growth/economia vai perguntar se esse é o cliente ideal. Dizer em uma frase o que a Tquiper transporta e por que espera em doca.
- **Card misturado.** O card `sector` junta a carta da Tquiper com as respostas do SETCESP e da transportadora, sob o rótulo "setor". A carta é o fato mais forte da seção e está escondida no card mais fraco.
- **Deploy não confirmado.** Com o envio às 14h30, confirme que `/home` e `/llms.txt` servem o texto da Tquiper antes de gastar crédito. Divergência entre o site no ar e o código desconta em V2 (aderência).

## Pontuação

| # | Critério | Nota (0-10) | Justificativa |
|---|---|---|---|
| H1 | Execução técnica | 8 | Mesmo do `58262ce`: site, painel da CCO e demo do app estão no ar (HTTPS na Vercel) e os 188 testes passam. Este commit só muda texto. |
| H2 | Implementação técnica | 8 | Separação por features, i18n tipado (`homeEn: typeof homePt` pega chave faltando), Biome e CI. Sem mudança neste commit. |
| H3 | Impacto | avaliado no projeto | A carta de intenção sobe a tração (C7/D7) se tiver prova. |
| H4 | Comunicação | avaliado no projeto | |
| | **Total** | **16/20** | |

## Eliminatórios

| # | Regra | Status | Nota |
|---|---|---|---|
| X1 | Código criado no período | OK | primeiro commit em 22/11/2026 |
| X4 | Repo público, não é fork | OK | |
| X6 | Sem dado pessoal real | OK (RISCO falso positivo) | os telefones são exemplo E.164. A Tquiper aparece só como empresa e "dono", sem nome. |
| — | Segredo no git | OK | sem `.env` e sem credencial |
| — | Mocks e terceiros no README | OK | |
| — | Links de demo e vídeo no README | OK | `rodar-web-beta.vercel.app/home` |

## Maior retorno

1. **Pôr a prova da carta em `evidence/validacao-campo.md`:** dia, papel de quem assinou, escopo, metas do piloto, data de início e "a Tquiper autorizou a citação". Se possível, junte um trecho ou um PDF sem dados pessoais. Protege C7 no deck e a credibilidade no V1. Cerca de 10 min. Sem essa prova, a afirmação pode descontar como dado não verificável.
2. **Acabar com a contradição:** "quatro pontos" vira "cinco" (pt/en e evidence), e "Próximo passo" passa a falar do piloto da Tquiper. Cerca de 5 min. Evita −1 de contradição em V3 e no texto lido pela Firecrawl.
3. **Tirar a Tquiper do card "setor" e dar a ela um card próprio de tração**, com uma frase sobre o que ela transporta. Depois, conferir no ar o `/home` e o `/llms.txt`. Cerca de 10 min. Dá destaque à prova social no V1 e evita o desconto de aderência no V2.

## Observações

- O commit diz "nenhuma operação real usou a RODAR até 12/12/2026", e isso mantém a honestidade intelectual, que é um ponto forte. Nenhuma REGRESSÃO dos pontos fortes do site: a proposta de valor, as fontes (IER, ANTT, CNTA) e a transparência continuam.
- Faltam 23 min para as 14h30. Um envio pior substitui o melhor. Só reenvie depois de conferir que a produção serve este commit.
