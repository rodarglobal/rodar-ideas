# Final 12/12: avaliação real, tentativa 2 (slides)

Avaliação real dos slides com o deck v5 (`RODAR_pitch_investidores_v5.pdf`, 15 slides), colada no chat por Henry às 13h56. O agente `judge` usa este arquivo, junto com a [tentativa 1](tentativa-1.md), para calibrar o V3 do modo `final` e o modo `palco`.

**Notas:** não registradas aqui (V1, V2, V3 e geral ainda a preencher). A simulação das 13h42 deu V3 = 5,84.

## V3 · Slides

### Resumo do Gemini

O deck se destaca pela narrativa clara, pela hierarquia visual e por uma honestidade intelectual rara no estágio inicial (protótipo de 1 mês no Hack Brasil 2026): separa bem o que foi observado em campo do que ainda é hipótese. O problema de espera nas docas é real, urgente e bem embasado em dados do setor e nas entrevistas na Heineken Itu. Para um investidor early-stage, ainda faltam:
- pilotos, cartas de intenção ou validação real da voz com motoristas em campo;
- a prova do ROI para a transportadora que paga e do mecanismo pelo qual o aviso reduz a fila física nos CDs;
- margem e custo de IA e telefonia para os R$ 100 por caminhão/mês;
- go-to-market e concorrência com profundidade;
- histórico profissional dos fundadores e o detalhe do pedido de investimento.

### Resumo do Nemotron

Problema real e urgente, com dados de mercado (IER 2025, CNTA 2025, ANTT) e pesquisa de campo na Heineken e com o SETCESP. Fit fundador-mercado forte (o pai do fundador é motorista), e o time construiu o produto e fez a descoberta em um mês. A voz contextual integrada a TMS e telemetria tem uma hipótese de diferenciação clara. Ainda é pré-seed: preço e margem não validados, nenhum piloto ou cliente, demo com dado fictício, sem unit economics nem CAC/LTV. O TAM/SAM/SOM é de baixo para cima e conservador, mas depende de premissas de adoção e preço não testadas. O go-to-market é lógico, mas sem canais nem cronograma.

### Pontos fortes (preservar)

- Problema claro, urgente e quantificado: a abertura pessoal (slides 2-3) liga-se aos dados de espera na Grande SP (até 11h40 em CDs, mais de 90% dos autônomos sem estadia, slide 4) e à pesquisa com 20 motoristas na Heineken Itu (70% esperaram mais de 5h, slide 5).
- Honestidade intelectual: o deck declara a falta de clientes e pilotos (slide 5), o dado fictício no painel (slide 7), a vantagem como hipótese (slide 9) e o preço, a receita e a margem não validados (slide 11).
- Velocidade de execução: protótipo web funcional com simulação em um mês (slide 7), além das conversas com motoristas, recebedores, o coordenador da Heineken, a indicação de um diretor do SETCESP e o contato de uma transportadora (slides 5 e 14).
- TAM/SAM/SOM de baixo para cima e auditável (slides 8 e 12): 1,7 milhão de veículos de tração na ANTT, 101,2 mil no recorte de SP, meta de 20 clientes × 50 caminhões em 36 meses.
- Narrativa legível e design limpo, com contraste alto.
- Fit fundador-problema: Henry e a rotina do pai caminhoneiro (slides 3 e 14).
- Arquitetura sensata: camada de voz sobre os sistemas que já existem (TMS, telemetria), sem substituí-los.

### Pontos a melhorar (o que custou a nota)

1. **Validação do produto e do canal de voz (slides 5, 6 e 7):** os 843 testes são sinal de engenharia, não de tração. Não há piloto, LOI nem teste de campo da voz com motorista real (ruído de cabine, 4G instável na rodovia, sotaque, atrito de adotar um app em vez do WhatsApp). O slide 7 mostra só o painel da CCO com dado fictício, sem a experiência de voz do motorista nem o fluxo do recebedor.
2. **Incentivo e causalidade (slides 4, 6 e 10):** o deck não mostra como avisar o recebedor reduz uma fila causada por gargalo físico ou de agendamento da doca, nem dá em R$ o ROI para a transportadora pagar pelo registro de estadia de autônomos contratados por viagem, ainda mais se hoje mais de 90% não recebem estadia.
3. **Unit economics (slides 9, 10 e 11):** sem custo variável de voz por IA e telefonia contra os R$ 100 por caminhão/mês, sem CAC, sem tempo e custo de integração com TMS/ERP/OCOREN. Não fica claro como cobrar "por caminhão/mês" quando a transportadora contrata o autônomo por viagem.
4. **Concorrência (slide 9):** não há mapa de concorrentes em TMS, torre de controle, telemetria e bot de WhatsApp logístico. A defesa por "contexto + automação + rastreabilidade" é só hipótese.
5. **Go-to-market (slide 13):** "Piloto → Conversão → Expansão" sem canal repetível, perfil do decisor, ciclo de venda, uso dos parceiros (embarcador/Heineken, SETCESP) nem como trazer ao mesmo tempo o motorista autônomo e a doca.
6. **Escala e "por que agora" (slides 8 e 12):** o SOM de R$ 1,2 milhão de ARR em 36 meses (20 clientes) é modesto para um fundo de venture capital. O "por que agora" é uma frase genérica, sem gatilho regulatório nem curva de custo e latência da voz por IA. No slide 12, filtros estimados (25% elegíveis, frota média de 40) aparecem como "medidos".
7. **Equipe (slide 14):** só o papel de cada um no mês do projeto, sem formação, experiência anterior em logística, IA ou venda B2B, nem se o time segue full-time depois do hackathon.
8. **Inconsistências e pedido (slides 5, 8, 12 e 15):** erro de data no slide 5 ("nov–dez/2026"); mercado dividido entre os slides 8 e 12; o slide 15 pede "investidores e conexões" sem valor da rodada, uso dos recursos, metas do piloto nem contato além da URL da demo.

Esses oito itens viraram o *Checklist do deck* (C1-C10) do V3 em [`.claude/agents/judge.md`](../../.claude/agents/judge.md).
