# ADRs — QJRun

ADR (*Architecture Decision Record*) é um registro curto de uma decisão técnica importante: contexto, decisão tomada e consequências. Cada ADR é imutável — se a decisão mudar, cria-se um novo ADR que substitui o anterior.

## Decisões técnicas (modelo do projeto base)

| ADR | Título | Status | Data |
|---|---|---|---|
| [001](001-escolha-de-stack.md) | Stack tecnológica da plataforma QJRun | Aceito | 05/10/2026 |
| [002](002-banco-de-dados.md) | Persistência de dados do QJRun | Aceito | 05/10/2026 |

## Convenção de escrita

1. **Contexto**: o problema ou necessidade que motivou a decisão.
2. **Decisão**: o que foi escolhido, de forma clara.
3. **Alternativas consideradas**: o que foi avaliado e por que não foi escolhido.
4. **Consequências**: o que ganhamos e o que assumimos de custo/risco (positivas e negativas).
5. **Revisão**: quando a decisão deve ser reavaliada.

> As ADRs 001 e 002 seguem o modelo exigido na entrega — seções separadas por `---`, com **Contexto → Decisão → Alternativas consideradas → Consequências → Revisão** —, mas todo o conteúdo foi escrito a partir das histórias, personas e entrevistas do QJRun.

> Referência de estrutura e qualidade: repositório IFgram (usado apenas como referência, não como conteúdo a copiar).
