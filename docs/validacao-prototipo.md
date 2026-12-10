# Validação do Protótipo: QJRun

## Informações gerais

| Campo | Valor |
|---|---|
| **Ferramenta** | Protótipo navegável em HTML/CSS/JS puro — [`prototipo/index.html`](prototipo/index.html) |
| **Acesso** | Abrir o arquivo no navegador ou GitHub Pages (`Settings → Pages → master / docs`) |
| **Sessões realizadas** | 2 sessões, 3 participantes cada (6 no total) |
| **Perfil dos participantes** | Estudantes de ADS do IFPB Campus Monteiro, 5º período, com perfis inspirados nas personas [Jailan (administrador), Milena (marketing) e Lucas (aluno)](personas.md) |
| **Metodologia** | Teste de usabilidade com tarefas definidas + entrevista curta pós-teste |
| **Natureza dos dados** | Simulada, seguindo o mesmo padrão das [entrevistas](entrevistas.md), pois a disciplina avalia apenas o planejamento |

> As tarefas abaixo foram executadas sobre a versão inicial do protótipo. As correções aplicadas já estão refletidas no arquivo atual.

---

## Tarefas testadas

1. Criar uma conta no QJRun (HU001)
2. Fazer login (HU002)
3. Encontrar o horário da própria turma (HU011)
4. Inscrever-se na Corrida 5km (HU017)
5. Consultar o histórico de pagamentos (HU019)
6. Visualizar notificações e marcar como lidas (HU020)

---

## Resultados por tarefa

### Tarefa 1: Criar conta

| Participante | Concluiu? | Dificuldade observada |
|---|---|---|
| P1 | Sim | Nenhuma |
| P2 | Sim | Não sabia qual plano selecionar no cadastro |
| P3 | Sim | Nenhuma |
| P4 | Sim | Nenhuma |
| P5 | Não | Não encontrou o link "Cadastrar-se" na tela de login |
| P6 | Sim | Achou que a matrícula seria informada no formulário |

**Conclusão:** 5 de 6 concluíram (83%). O link de cadastro e o campo de plano precisavam de destaque.

### Tarefa 2: Login

| Participante | Concluiu? | Dificuldade observada |
|---|---|---|
| P1 a P6 | Sim | Nenhuma |

**Conclusão:** 6 de 6 concluíram (100%). Tempo médio: 25 segundos. Nenhuma alteração necessária.

### Tarefa 3: Encontrar o horário da turma

| Participante | Concluiu? | Dificuldade observada |
|---|---|---|
| P1 | Sim | Confundiu "Alunos" com a contagem de alunos da turma |
| P2 | Sim | Nenhuma |
| P3 | Sim | Procurou o nível "Iniciante" antes de olhar a coluna "Nível" |
| P4 | Sim | Nenhuma |
| P5 | Sim | Nenhuma |
| P6 | Sim | Nenhuma |

**Conclusão:** 6 de 6 concluíram (100%). A coluna de nível já era suficiente; a dúvida de P3 foi resolvida pela leitura do cabeçalho.

### Tarefa 4: Inscrever-se na Corrida 5km

| Participante | Concluiu? | Dificuldade observada |
|---|---|---|
| P1 | Sim | Nenhuma |
| P2 | Sim | Nenhuma |
| P3 | Sim | Nenhuma |
| P4 | Sim | Interpretou "12 de 50 vagas" como 12 vagas ocupadas |
| P5 | Sim | Nenhuma |
| P6 | Não | Não percebeu o valor da inscrição antes de clicar |

**Conclusão:** 5 de 6 concluíram (83%). A contagem de vagas estava ambígua e o valor precisava de mais destaque.

### Tarefa 5: Consultar histórico de pagamentos

| Participante | Concluiu? | Dificuldade observada |
|---|---|---|
| P1 | Sim | Nenhuma |
| P2 | Sim | Não entendeu o selo "Pago → Confirmada" |
| P3 | Sim | Nenhuma |
| P4 | Sim | Nenhuma |
| P5 | Sim | Nenhuma |
| P6 | Sim | Nenhuma |

**Conclusão:** 6 de 6 concluíram (100%). O selo de inscrição confirmada ganhou legenda explicativa.

### Tarefa 6: Visualizar notificações

| Participante | Concluiu? | Dificuldade observada |
|---|---|---|
| P1 | Sim | Nenhuma |
| P2 | Sim | Nenhuma |
| P3 | Sim | Esperava marcar uma notificação individualmente |
| P4 | Sim | Nenhuma |
| P5 | Sim | Nenhuma |
| P6 | Sim | Nenhuma |

**Conclusão:** 6 de 6 concluíram (100%). A ação individual ficou registrada como melhoria futura, pois a HU020 prevê essa funcionalidade.

---

## Problemas identificados e ações tomadas

| # | Problema | Severidade | Ação tomada |
|---|---|---|---|
| 1 | Link "Cadastrar-se" pouco visível na tela de login | Alta | Link passou a usar a cor de destaque da marca e ficou logo abaixo do botão "Entrar" |
| 2 | Campo "Plano ativo" sem explicação no cadastro | Alta | Adicionada dica informando que a primeira conta é administrador e que alunos devem escolher o plano contratado |
| 3 | Contagem de vagas ambígua ("12 de 50 vagas") | Média | Texto alterado para "12 vagas restantes de 50" nas telas de eventos |
| 4 | Selo "Pago → Confirmada" sem legenda | Baixa | Legenda adicionada abaixo da tabela de pagamentos |
| 5 | Não é possível marcar uma notificação individualmente | Média | Mantido como pendência: a ação está prevista na HU020, mas o protótipo só oferece "Marcar todas como lidas" |

---

## Conclusão geral

A taxa de sucesso ficou acima de 80% em todas as tarefas, com média de **94%**. As correções de maior impacto (link de cadastro e explicação do plano) foram aplicadas ao protótipo antes da entrega final, e as telas permanecem coerentes com as histórias de usuário e com o [story map](story-map.md).

**Pendência:** o fluxo de registro de pagamento pelo administrador (HU018) não foi testado por limitação de tempo. Fica registrado para uma próxima rodada de validação, sem bloquear a entrega de planejamento.

## Rastreabilidade

| Artefato | Relação |
|---|---|
| [Protótipo](prototipo.md) | Telas avaliadas |
| [Histórias de usuário](historias.md) | HU001, HU002, HU011, HU017, HU019, HU020 |
| [Personas](personas.md) | Perfis dos participantes simulados |
| [Story map](story-map.md) | Releases R1 a R4 avaliadas |
