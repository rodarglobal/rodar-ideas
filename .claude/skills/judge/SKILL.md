---
name: judge
description: Avalia se uma ideia, um repositório de código ou o projeto está dentro das regras do Hack Brasil 2026 e quanto pontua na rubrica oficial (HACKATHON.md, H1-H4 de 0 a 10, mínimo 20/40 para a final). Sem argumento, avalia todas as ideias em ideas/ e monta o ranking; com um slug, avalia essa ideia; com rodar-backend, rodar-web ou rodar-mobile, avalia só esse repositório (repos/<repo>/score.md); com "projeto" ou "entrega", faz o checklist pré-submissão dos repositórios rodar-backend, rodar-web, rodar-mobile e rodar-keycloak e atualiza o STATUS.md da raiz; com "final", simula os 3 jurados virtuais da final de 12/12 (site no ar, repositório, slides; média 0-10) calibrados pela nota real; com "palco", avalia o pitch de 5 min pelos 4 critérios humanos do pódio. Na CI (.github/workflows/judge.yml), cada push na main de um repo de código roda o judge do repo e depois o do projeto. Use quando perguntarem "está nas regras?", "quanto pontua?", "vamos para a final?", "podemos entregar?", "vale reenviar?", "como está o pitch?".
argument-hint: "[<slug da ideia> | todas | rodar-backend | rodar-web | rodar-mobile | projeto | final [<link> <repo> <slides>] | palco [<deck>]]"
---

# Judge

Alvo: $ARGUMENTS

## 1. Escolher o modo

- Vazio ou `todas` → **todas as ideias**: cada `ideas/*.md` exceto `TEMPLATE.md` e `README.md`.
- Um slug ou caminho em `ideas/` → **uma ideia**.
- `rodar-backend`, `rodar-web`, `rodar-mobile` (ou `backend`, `web`, `mobile`) → **modo repositório**: só esse repo, com o `repos/<repo>/` deste. O repo precisa estar clonado ao lado (`../<repo>`); senão, clone.
- `projeto`, `entrega` → **modo projeto**. Os repositórios de código precisam estar clonados ao lado deste (`../rodar-backend` etc.) ou em `../rodarglobal/`. Se não estiverem, clone com `git clone https://github.com/rodarglobal/<repo>`.

- `final` → **modo final** (os 3 jurados virtuais de 12/12). Os padrões são os da [última tentativa](../../../docs/final/tentativa-1.md): link `https://rodar-web-beta.vercel.app/home`, repositório `https://github.com/rodarglobal/rodar` e o deck mais recente que o usuário indicar (`.pptx` ou `.pdf`). Os argumentos depois de `final` substituem esses padrões.
- `palco` → **modo palco**: o deck com as notas do apresentador.

### Juntar as entradas do modo final (antes de delegar)

Salve tudo numa pasta temporária. Nada disso vai para o git.

```bash
U=https://rodar-web-beta.vercel.app; D=$(mktemp -d)
python3 scripts/sonda-site.py $U/home --saida $D > $D/sonda.md; cat $D/sonda.md
git clone --depth 1 https://github.com/rodarglobal/rodar $D/repo && sh scripts/check-rules.sh $D/repo > $D/check-rules.txt
```

- O judge roda o *Checklist do deck* (C1-C10), feito da avaliação real do deck v5 ([tentativa 2](../../../docs/final/tentativa-2.md)). Na resposta, liste os C que faltam.
- Deck `.pptx`: extraia o texto e as notas com `python3 -c` + `python-pptx`, ou com o script `slide_text.py` da skill pptx. Deck `.pdf`: use `pdftotext -layout`.
- **A sonda lê o link como o jurado do site** ([`scripts/sonda-site.py`](../../../scripts/sonda-site.py)):
  - direto por HTTP: tempo de resposta, peso, `robots.txt`, `llms.txt`, `sitemap.xml` e o HTML sem JavaScript;
  - pela **Firecrawl**: a página renderizada em markdown, no desktop e no celular, sem cache. É esse markdown que o modelo do jurado lê.
  - Ela grava em `$D`: `sonda.md` (a ficha), `sonda.json`, `home.html`, `headers.txt`, `timing.txt`, os três arquivos de robô, `firecrawl-desktop.md` e `firecrawl-celular.md`.
- **Chave da Firecrawl:** `FIRECRAWL_API_KEY` no ambiente ou no `.env` deste repositório (ignorado pelo git). Cada execução gasta 3 leituras. Nunca mostre a chave.
- **Sem chave**, a sonda faz só as leituras diretas e avisa. Diga no relatório que V1 foi julgado sem a Firecrawl.
- A Firecrawl guarda cópia de cada página por até 2 dias. A sonda lê a cópia guardada e depois faz a leitura fresca, que **renova a cópia**. Rode a sonda logo antes de gastar um crédito, para o jurado não ler o site antigo.
- Se o host do link estiver bloqueado pela rede, diga isso e use a última avaliação real de V1, sem inventar nota.

## 2. Delegar ao agente `judge`

Passe ao subagente **judge**: o modo, os arquivos alvo e a data/hora atual (`TZ=America/Sao_Paulo date '+%Y-%m-%d %H:%M'`). Em **todas as ideias**, chame um judge por ideia (podem rodar em paralelo). Depois **você** atualiza a tabela *Ranking* de `ideas/README.md`.

No modo repositório, rode antes `sh scripts/check-rules.sh ../<repo>` e passe a saída ao judge. Ele escreve `repos/<repo>/score.md`.

No modo projeto, rode antes `sh scripts/check-rules.sh` e passe a saída ao judge. Ele lê os `repos/*/score.md` e `repos/*/STATUS.md`, escreve o relatório em `docs/report/` e reescreve o `STATUS.md` da raiz.

No modo final, passe ao judge a pasta das entradas e a hora atual. Passe também quantos créditos restam, se o usuário disser. Ele escreve `docs/report/final-<YYYYMMDD-HHMM>.md` e o topo do `STATUS.md`. No modo palco, ele escreve `docs/report/palco-<YYYYMMDD-HHMM>.md`.

**Depois de cada envio real**, registre a nota e os comentários dos jurados em `docs/final/tentativa-<n>.md`, no mesmo formato da tentativa 1. É a calibração do próximo `/judge final`.

## 3. Ranking (modo ideias)

Ordene pela soma, depois H1 e H3 (desempate oficial). Atualize o *Status* das ideias para `avaliada`, menos as que já estão `escolhida` ou `descartada`.

## 4. Responder

No máximo ~12 linhas:

- Tabela curta: ideia ou repo, nota (/40, ou /20 no modo repositório), alerta principal.
- **Passa dos 20/40?** Sim ou não, e o que mais ameaça.
- As 3 mudanças de maior retorno.
- Modo projeto: FALHAs primeiro, depois o tempo até 30/11 23h59. Depois do prazo, lembre que os repos estão congelados até as 10h de 12/12.
- Modo final: tabela *Site no ar · Repositório · Slides do pitch · Geral*, em /10 e em %, simulada contra a real, o que precisa melhorar em cada um (ganho no item e na geral, em pontos e p.p.), as REGRESSÕES, se vale gastar um crédito e o tempo até 14h00 (meta) e 14h30 (prazo).
- Modo palco: a nota /40, as 3 perguntas mais prováveis do júri e o que cortar para caber em 5 min.

Não commite. Se o usuário quiser salvar, use `/commit` (relatório de judge é `docs:`, sem trailers). Na `main`, um `repos/<repo>/score.md` novo dispara a CI, que refaz o judge do projeto.
