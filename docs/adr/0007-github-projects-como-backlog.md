# ADR 0007: GitHub Projects como ferramenta de backlog

- **Status:** Aceito
- **Data:** 2026-09-14
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

A entrega exige backlog no GitHub Projects, com Definition of Ready e Definition of Done. Como o repositório já está no GitHub e as histórias são documentadas em Markdown, usar outra ferramenta criaria duplicação de informações e exigiria sincronização manual.

## Decisão

Usar o **GitHub Projects** como única fonte de verdade do backlog. Cada HU vira uma issue com título `HUxxx - Nome`, corpo com a história e critérios de aceitação, labels de épico/tipo/release/prioridade/MoSCoW/Size/Sprint e milestone da release. O board terá as colunas `Backlog`, `Ready`, `In Progress`, `Review` e `Done`, campos personalizados **Épico, MoSCoW, Size e Sprint**, e as definitions serão linkadas na descrição do projeto. A correspondência é: release = milestone, sprint = iteração, prioridade = urgência e MoSCoW = valor dentro da release.

## Consequências

### Positivas
- Issue, código e documentação ficam no mesmo lugar, com histórico rastreável.
- A entrega pode ser verificada abrindo o link do Projects — não depende de captura de tela.
- Facilita a rastreabilidade entre release (milestone), épico (label) e história (issue).

### Negativas
- Exige disciplina para manter issue e `historias.md` consistentes.
- GitHub Projects v2 tem API GraphQL para automação; a criação inicial é feita por script/importação e o board é configurado na interface.
- Sem integração com GitLab ou Jira, se o time mudar de plataforma será preciso migrar.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| Jira/Trello | Fora do ecossistema do repositório e exigiria nova conta |
| Backlog apenas em Markdown | Não atende o requisito "backlog no GitHub Projects" |
| Planilha | Perde rastreabilidade e histórico de mudanças |

## Referências

- [`backlog/README.md`](../backlog/README.md) — passo a passo de criação
- [`definition-of-ready.md`](../definition-of-ready.md)
- [`definition-of-done.md`](../definition-of-done.md)
