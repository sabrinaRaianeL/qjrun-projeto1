# ADR 0002: Aplicação web em camadas

- **Status:** Aceito
- **Data:** 2026-08-10
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

A visão do produto prevê uma aplicação web responsiva acessada por administrador, personal trainer e aluno. As entrevistas reforçaram a necessidade de interface simples e de acesso pelo navegador do celular. Também há regras de negócio que devem ser compartilhadas por várias telas (vagas, status de pagamento, permissões).

## Decisão

Organizar o QJRun em **quatro camadas**: frontend web responsivo → API REST → camada de domínio com as regras de negócio → banco de dados relacional. A autenticação e as notificações serão serviços transversais acionados pela camada de domínio.

## Consequências

### Positivas
- Interface pode mudar sem alterar as regras de negócio.
- Um único backend serve os três perfis, com autorização centralizada.
- Banco relacional combina com dados estruturados: alunos, planos, turmas, pagamentos e inscrições.

### Negativas
- Mais estrutura inicial do que uma aplicação monolítica simples.
- Exige definição clara de contratos entre frontend e API.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| Aplicação desktop | Contraria a entrevista com o aluno, que precisa acessar pelo celular |
| Planilhas + WhatsApp | É exatamente o problema que o projeto pretende resolver |
| Banco de dados NoSQL | Relacionamentos entre alunos, planos, turmas e pagamentos são o núcleo do domínio |

## Referências

- [`visao.md`](../visao.md) — solução em alto nível
- [`diagrama.md`](../diagrama.md) — arquitetura em camadas
