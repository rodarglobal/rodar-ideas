# Final 12/12: avaliação real, tentativa 1

Enviada por Henry às 11h08 no painel (hackbrasil.com/painel/final). É a nota que conta até haver outro envio. O agente `judge` usa este arquivo para calibrar o modo `final`: a nota simulada de cada jurado não pode se afastar mais de 1 ponto desta sem dizer o que mudou desde o envio.

**Nota geral: 6,81 / 10** = média simples das três: (7,30 + 9,00 + 4,14) / 3.

| Jurado virtual | O que recebeu | Nota |
|---|---|---|
| V1 · Site no ar (Firecrawl) | `https://rodar-web-beta.vercel.app/home` | **7,30** |
| V2 · Repositório (Cognition Devin) | `https://github.com/rodarglobal/rodar` | **9,00** |
| V3 · Slides (Gemini 4,30 + Nemotron 3,98, média) | PDF de 9 slides no Google Drive | **4,14** |

## V1 · Site no ar: 7,30

**Pontos fortes (preservar):**
- Proposta de valor objetiva e específica para o transporte rodoviário: o agente de voz avisa o recebedor, registra a espera e estima a estadia. A jornada de adoção é clara, com calculadora interativa e FAQ direto.
- Fatos citáveis para GEO, com fontes públicas e links diretos: IER 2025 (IPTC/SETCESP), Lei 11.442/2007, ANTT Nota Técnica SUROC nº 4102/2026, CNTA, DECOPE/NTC e STF ADI 5322.
- Transparência alta: o site sinaliza dados fictícios, a ausência de piloto e os requisitos de integração.
- `llms.txt` responde HTTP 200, em Markdown organizado, com links para as demos, a documentação da API e o repositório.
- O HTML tem um fallback em texto para quem lê sem JavaScript.
- Respostas HTTP 200 limpas na página principal (conteúdo inteiro), em `robots.txt` e em `llms.txt`.

**Pontos a melhorar:**
- SEO técnico:
  - o `title` é "RODAR · CCO" e a `meta description` termina em "Demonstração local";
  - faltam `link rel=canonical`, as tags Open Graph e Twitter e o JSON-LD (Organization, SoftwareApplication, FAQPage).
- Semântica:
  - o único marco semântico é um `<article id="rodar-texto">` escondido em 1 px, com um H1 que descreve a si mesmo ("RODAR: versão em texto da página inicial");
  - esse mesmo H1 se repete no HTML de todas as rotas;
  - não há `<main>`, `<header>`, `<nav>` nem `<footer>`.
- `robots.txt` responde 200, mas o conteúdo veio vazio ou truncado. O jurado não conseguiu ler as regras por robô.
- Prova social ainda inicial: não há piloto nem clientes com nome, só relatos anônimos de 2 recebedores.
- O contato é só demonstrativo e manda o interessado abrir uma issue no GitHub.
- O site está num subdomínio de prévia (`*.vercel.app`), não num domínio próprio.
- Há um erro de espaçamento no texto extraído: "Fale com o timee combinamos".

## V2 · Repositório: 9,00

**Pontos fortes (preservar):**
- Arquitetura robusta e modular, com API, serviços, domínio e infraestrutura separados.
- Muitos testes automatizados, de unidade e de integração, no backend.
- WebSockets/SSE e voz (LiveKit).
- Documentação detalhada e infraestrutura como código (Terraform/AWS).

**Pontos a melhorar:**
- Arquivos de configuração de IDE e diretórios locais (`.idea`) versionados.
- A complexidade do monorepo é alta: web, backend, mobile e keycloak no mesmo repositório.

## V3 · Slides: 4,14

Os dois modelos leram o deck como **investidores early-stage**, com oito dimensões de triagem, e não só pelos quatro itens do briefing (clareza, comunicação simples, proposta de valor e prova social).

**Pontos fortes (preservar):**
- Narrativa coesa: história, dor, solução, demo, negócio e fechamento.
- Contraste alto, pouco texto por slide e hierarquia visual limpa.
- Dor real e quantificada com fontes: 11h40 em CDs e média de 5h09 (IER 2025); 91% sem estadia (CNTA 2025).
- O storytelling pessoal (o pai caminhoneiro) liga a dor a uma motivação autêntica.
- Transparência: o deck separa dado real de simulação ("dados fictícios", "preço em validação").
- Solução por voz, sem as mãos, adequada ao motorista. Demo ponta a ponta com 326 testes.
- Modelo de receita simples: a transportadora paga, e o valor percebido é maior que o custo (R$ 100 × R$ 146/h).

**Pontos a melhorar (o que custou a nota):**
1. **Mercado:** não há TAM/SAM/SOM nem a tese de "por que agora".
2. **Go-to-market:** não há cliente ideal, canal, ciclo de venda, nem explicação de como convencer o recebedor.
3. **Equipe:** não há slide com nomes, papéis e experiência.
4. **Contradição:** os slides prometem "provar" a hora parada, mas a tela diz "o cálculo não é um comprovante de cobrança", e o motivo vem só "dito pelo motorista".
5. **Concorrência e defensibilidade:** o deck não compara o RODAR com rastreador/GPS, agendamento de doca e WhatsApp, nem diz o que impede um incumbente de copiar.
6. **Tração:** 326 testes são métrica de engenharia, não validação. Faltam entrevistas, cartas de intenção (LOI) e piloto.
7. **Unit economics:** faltam CAC, LTV, churn, payback, custo de voz e margem.
8. **Público desalinhado:** a dor citada é do autônomo (91%), mas quem paga é a transportadora, e o deck não liga os dois.
9. Os dados fictícios e as estimativas (NTC 2016 corrigida) pesam contra quem lê como investidor.

## Causa provável do `robots.txt` ilegível

Conferido em 12/12: `/robots.txt` e `/sitemap.xml` respondem 200 com 16.156 bytes, o mesmo tamanho de `/home`. O rewrite da SPA na Vercel devolve o `index.html` no lugar desses arquivos. Já `/llms.txt` (14.064 bytes) é servido de verdade.

## O que mudou depois desta tentativa

O deck v2 (14 slides) acrescenta:
- validação de campo (slide 5);
- quem usa e quem paga (slide 7);
- custo e retorno por caminhão (slide 9);
- mercado e "por que agora" (slide 10);
- equipe (slide 11);
- concorrência e go-to-market (anexos).

Troca também "provar" por "registrar", e diz que o registro tem horário, GPS do app e a fala do motorista. Site e repositório: sem mudança até este registro.
