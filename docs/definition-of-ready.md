# Definition of Ready (DoR) — QJRun

Uma história de usuário **só entra no Sprint/Backlog de execução** quando todos os critérios abaixo estão satisfeitos. Se qualquer item faltar, a história volta para refinamento e não é priorizada para desenvolvimento.

## Checklist da história

- [ ] Está escrita no formato **"Como [ator], quero [ação], para [valor]"**.
- [ ] Possui **épico** definido (Autenticação, Gestão de Planos, Gestão de Alunos, Gestão de Turmas, Eventos, Pagamentos, Comunicação).
- [ ] Possui **critérios de aceitação** claros, observáveis e testáveis — sem termos vagos como "rápido", "bonito" ou "amigável".
- [ ] Descreve **quem pode executar** a ação (perfil de acesso: administrador, personal trainer ou aluno).
- [ ] Define o **comportamento esperado em caso de erro** (ID inexistente, dado duplicado, campo obrigatório ausente, vagas esgotadas etc.).
- [ ] Define o **estado inicial** do registro após a operação (ativo/inativo, pendente/pago, contagem zero etc.).
- [ ] Possui **estimativa de esforço** (pontos de história: 1, 2, 3, 5 ou 8).
- [ ] Possui **valor de negócio** explícito ou está ligada a uma release do [story map](story-map.md).
- [ ] **Dependências** identificadas e resolvidas ou sinalizadas no story map.
- [ ] Quando muda a interface, existe **referência visual** no [protótipo](prototipo.md).
- [ ] Quando há decisão técnica relevante, existe **ADR** correspondente em [`adr/`](adr/README.md).
- [ ] A **Definition of Done** aplicável está clara para quem vai executar.
- [ ] Foi **revisada por outro integrante** da equipe e aprovada no refinamento.

## Checklist do item no GitHub Projects

- [ ] Título no padrão `HUxxx - Nome da história`.
- [ ] Corpo da issue com a história e os critérios de aceitação.
- [ ] Labels de **épico**, **tipo** e **release** aplicadas.
- [ ] **Milestone** da release (R1, R2, R3 ou R4) definida.
- [ ] Prioridade definida (ordem no backlog ou campo de prioridade).
- [ ] Responsável (assignee) definido quando aplicável.

> Regra prática: **se não dá para explicar como testar, ainda não está pronto.**
