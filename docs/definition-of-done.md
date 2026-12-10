# Definition of Done (DoD) — QJRun

Uma história, tarefa ou artefato **só é considerado concluído** quando todos os critérios aplicáveis abaixo foram verificados. "Está quase" não conta: marcar como Done sem passar por esta checklist é o que gera backlog invisível e dívida de documentação.

## 1. Para histórias de usuário (código)

- [ ] Todos os **critérios de aceitação** da história foram implementados.
- [ ] Os fluxos de **erro** previstos nos critérios retornam mensagem adequada.
- [ ] Regras de **perfil de acesso** foram respeitadas (admin, personal trainer, aluno).
- [ ] **Testes automatizados** cobrem o caminho feliz e os principais cenários de erro.
- [ ] **Revisão de código** realizada: pull request revisado por outro integrante e aprovado.
- [ ] **Build e testes** passam sem erros no ambiente local e de homologação.
- [ ] **Documentação** atualizada: README, diagramas e ADRs afetados pela mudança.
- [ ] **Protótipo** atualizado caso a interface tenha mudado.
- [ ] Mudança **demonstrável** em ambiente de homologação (ou por screenshot/vídeo curto).
- [ ] História **aceita pelo responsável pelo produto** (dono do backlog).
- [ ] Issue movida para a coluna **Done** no GitHub Projects, com data de conclusão.

## 2. Para artefatos de documentação (Projeto I)

- [ ] Conteúdo completo: nenhum campo "A PREENCHER" ou placeholder restante.
- [ ] **Revisão por outro integrante** (segunda leitura) registrada em commit ou comentário.
- [ ] **Links internos** funcionam e apontam para os arquivos corretos.
- [ ] **Formatação Markdown** válida: tabelas, listas e blocos Mermaid renderizam corretamente.
- [ ] **Consistência**: nomes, numeração de HUs, perfis e regras iguais aos demais artefatos.
- [ ] Artefato listado no **índice do README** e no **backlog** quando aplicável.
- [ ] Alteração **commitada** com mensagem no padrão `docs: <descrição>` e enviada ao repositório remoto.

## 3. Para configuração do GitHub Projects

- [ ] Todas as issues com título, corpo, labels, milestone e responsável preenchidos.
- [ ] Colunas/status do board configurados: `Backlog`, `Ready`, `In Progress`, `Review`, `Done`.
- [ ] Campos de **Épico**, **MoSCoW**, **Size**, **Sprint**, **Prioridade** e **Estimativa** preenchidos em todas as histórias.
- [ ] Definition of Ready e Definition of Done **linkadas** na descrição do projeto.
- [ ] Board e repositório **públicos** e com acesso verificado em navegador anônimo.

> Regra prática: **Done significa que outra pessoa conseguiria retomar o trabalho sem precisar perguntar nada.**
