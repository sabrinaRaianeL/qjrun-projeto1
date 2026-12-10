# ADR 0001: Uso de ADRs para registrar decisões arquiteturais

- **Status:** Aceito
- **Data:** 2026-08-03
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

O QJRun terá decisões que afetam diretamente as histórias de usuário: forma de autenticação, exclusão de registros, versionamento de planos e ferramenta de backlog. Sem um registro escrito, essas decisões se perdem nas conversas e o time volta a discuti-las ou implementa cada história de um jeito diferente.

## Decisão

Adotar o formato **ADR (Architecture Decision Record)** para documentar toda decisão técnica relevante. Cada ADR terá contexto, decisão, consequências e alternativas; decisões substituídas recebem um novo ADR em vez de editar o antigo.

## Consequências

### Positivas
- Histórico rastreável do "porquê" por trás das regras de negócio.
- Novos integrantes conseguem entender o projeto sem depender de conversas antigas.
- Facilita a avaliação: cada escolha tem justificativa explícita.

### Negativas
- Custo extra de escrever e revisar um documento curto para cada decisão.
- Exige disciplina para não virar documentação desatualizada.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| Registrar decisões apenas em commits | Diff não explica contexto, alternativas nem consequências |
| Wiki externa | Cria outra fonte de verdade fora do repositório |
| Não registrar | Gera retrabalho e inconsistência entre artefatos |
