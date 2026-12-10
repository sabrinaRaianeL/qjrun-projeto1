# ADR 0005: Versionamento de planos na edição

- **Status:** Aceito
- **Data:** 2026-08-31
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

A HU006 diz que a edição de um plano deve **desativar a versão anterior e criar um novo registro ativo** com os dados atualizados, para não comprometer registros anteriores. Já a HU012 (edição de turma) diz explicitamente que o identificador e o status devem ser **preservados**. São duas regras diferentes para entidades diferentes, e precisam ser justificadas.

## Decisão

- **Planos:** edição gera uma **nova versão** (`versao + 1`), desativando a anterior. Alunos já cadastrados continuam apontando para a versão com que contrataram; a listagem de planos ativos mostra apenas a versão mais recente.
- **Turmas:** edição **atualiza o mesmo registro**, preservando `id` e `status`, pois turma é um grupo de treino e não um produto contratado.

## Consequências

### Positivas
- O valor contratado por um aluno no passado continua consultável, evitando disputas financeiras.
- A listagem de planos mostra sempre a oferta vigente.
- Turmas mantêm identidade estável, simplificando o vínculo com alunos.

### Negativas
- Planos com mesmo nome terão vários registros no banco; é preciso controlar qual é a versão ativa.
- A HU008 (alunos por plano) precisa deixar claro se consulta a versão vigente ou uma específica — adotamos consulta por ID de plano, que pode ser qualquer versão.
- Mais registros no banco e cuidado extra nas consultas de planos ativos.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| Editar o plano no mesmo registro | Perderia o valor histórico contratado pelo aluno |
| Criar tabela separada de histórico | Mais complexidade para o mesmo resultado |
| Versionar turmas também | Contraria a HU012 e não agrega valor — turma não é produto de cobrança |

## Referências

- HU006, HU008 e HU012 em [`historias.md`](../historias.md)
- ADR 0004 — exclusão lógica
