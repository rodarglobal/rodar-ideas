# ADR 0002: Dois agentes de decisão, feitos de mini-agentes, um de cada lado da doca

- **Status:** Accepted
- **Date:** 2026-12-18 09:47
- **Phase:** nenhuma aberta (depois da final de 12/12)
- **Deciders:** Henry (proposta aceita nesta sessão; levar ao time)

## Context

Na final de 12/12, os jurados apontaram que o deck não mostrava por que avisar o recebedor reduz uma fila causada pela doca, nem o retorno em R$ para a transportadora, nem o custo de IA e telefonia por caminhão ([tentativa 2](../final/tentativa-2.md), itens 2 e 3). O [ADR-0001](0001-integracao-setup-e-tres-dores.md) tratava o recebedor só como destino do aviso. Sem um motivo para o recebedor agir, o aviso não muda a doca.

## Decision

1. **Um agente de decisão de cada lado da doca.** O agente da transportadora se liga ao TMS, ao rastreador e ao financeiro. O agente do recebedor se liga ao agendamento ou ao YMS, quando existem, e ao porteiro pelo WhatsApp ou pela ligação quando não existem.
2. **Cada agente é feito de mini-agentes, um por escopo:**
   - **transportadora:** Voz do motorista, Rota e ETA, Janela, Registro (OCOREN), Estadia e cobrança;
   - **recebedor:** Portaria, Agenda de docas, Fila do pátio, Conferência, Custo de estadia.
   Uma **ficha da entrega** por lado guarda todo o contexto, e só o **coordenador** de cada lado fala com o outro, pelo núcleo RODAR, que troca só o mínimo (ETA, placa, chave da NF-e, doca, janela) e marca a hora.
3. **Os agentes decidem dentro de regras que cada empresa define uma vez.** As pessoas só informam (motorista, porteiro, conferente). Ficam fora dos agentes a recusa de carga e a contestação da estadia.
4. **IA só onde há linguagem humana:** 2 dos 10 mini-agentes (Voz e Portaria) usam modelo de linguagem; os outros são regras programadas.
5. **Quem paga continua sendo a transportadora** (mantém o ADR-0001). O recebedor entra pelo WhatsApp, sem comprar. O incentivo dele é a estadia acima de 5h, que é dele e passa a ser provada.

Detalhe em [`ideas/rodar.md`](../../ideas/rodar.md#evolução-depois-da-final-dois-agentes-de-decisão); diagrama e pitch em [`docs/ideias/`](../ideias/).

## Alternatives considered

| Alternative | Why not |
|---|---|
| Manter só o aviso ao recebedor (ADR-0001) | Não responde à crítica da final: o aviso sozinho não libera a doca |
| Um agente único e grande por empresa | Mistura escopos e regras de negócio num só prompt; mais caro e mais difícil de testar e auditar |
| Um "cérebro" central com os dados das duas empresas | Nenhuma das duas aceita abrir fila de doca, clientes ou custos para a outra |
| Vender também para o recebedor | Ciclo de venda duplo; quem sente o custo e paga é a transportadora |
| Agentes sem nenhuma pessoa no fluxo | Recusar carga exige ato físico e assinatura; quem paga a estadia é disputa comercial |

## Consequences

- **Good:**
  - Dá ao recebedor um motivo para agir e ao pitch um retorno em R$ (paga-se com 41 min a menos de espera por caminhão por mês, numa frota de 50).
  - Baixa o custo variável: a maior parte das decisões é regra, não chamada de modelo.
  - Cada mini-agente vira uma porta com adaptador real e fake, como no backend atual.
  - Embarcador e terminal portuário entram com o mesmo molde.
- **Bad / risks:**
  - **Quase tudo isto ainda não existe:** a negociação de janela, o WhatsApp, a leitura de XML, o rastreador real e o DOCCOB são roadmap. Hoje existem a voz, a ligação ao recebedor, o cálculo da estadia, o OCOREN e o painel. Não apresentar como pronto (regra 5 do ADR-0001).
  - O incentivo do recebedor depende de a estadia ser cobrada, e 84,7% dos autônomos não cobram.
  - O efeito do aviso na fila é hipótese até um piloto medir a espera antes e depois.
  - O WhatsApp Business cobra por mensagem iniciada pela empresa e exige modelos aprovados.
- **Plan changes:** nenhuma fase muda. Os itens do modelo entram no *Parking lot* do `PLAN.md`, marcados com ADR-0002.
