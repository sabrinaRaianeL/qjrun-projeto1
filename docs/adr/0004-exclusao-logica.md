# ADR 0004: Exclusão lógica para planos, turmas e alunos

- **Status:** Aceito
- **Data:** 2026-08-24
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

As histórias HU007, HU013 e HU021 pedem que planos, turmas e alunos deixem de aparecer nas listagens, mas **sem apagar o registro histórico**. Existe histórico financeiro (pagamentos) e de inscrição associado a esses cadastros: excluir fisicamente quebraria a rastreabilidade e os relatórios do clube.

## Decisão

Adotar **exclusão lógica (*soft delete*)**: os registros passam a ter um campo `status` com valores `ATIVO` e `INATIVO`. As listagens padrão filtram por `ATIVO`; os registros inativos permanecem no banco para consulta histórica. A desativação de turma só é permitida quando não houver alunos ativos vinculados (HU013).

## Consequências

### Positivas
- Histórico de pagamentos e inscrições preservado.
- Reativação futura é possível sem recriar o cadastro.
- Atende literalmente os critérios de aceitação das três histórias.

### Negativas
- Toda consulta precisa lembrar de filtrar registros inativos.
- Índices e unicidade precisam considerar o status (por exemplo, CPF duplicado entre ativos).
- Banco cresce com registros que não aparecem mais na interface.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| `DELETE` físico | Apagaria histórico financeiro e violaria os critérios de aceitação |
| Arquivar em outra tabela | Duplicaria estrutura e complicaria consultas históricas |
| Apenas esconder na interface | Registro continuaria ativo no banco e poderia ser reutilizado por engano |

## Referências

- HU007, HU013 e HU021 em [`historias.md`](../historias.md)
- Diagrama de estados em [`diagrama.md`](../diagrama.md)
- ADR 0005 — versionamento de planos
