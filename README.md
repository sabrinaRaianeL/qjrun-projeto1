# QJRun — Projeto I (ADS / IFPB Campus Monteiro)

Sistema de Gestão para Clube de Corrida (QJRun): uma aplicação web para centralizar alunos, planos de mensalidade, turmas de treino, pagamentos, eventos e comunicação — substituindo o controle manual feito em planilhas e no WhatsApp.

> **Projeto I — entrega final.** Este repositório reúne todos os artefatos de planejamento do semestre. O código-fonte (`src/`) fica reservado para o Projeto II.

## Equipe

| Integrante | Nome completo | Matrícula | Turma |
|---|---|---|---|
| 1 | Danilo Caboclo Tenorio da Silva | 202015020027 | Projeto 1 — 5º período |
| 2 | Sabrina Raiane Lima Barbosa | **A PREENCHER** | Projeto 1 — 5º período |

Detalhes em [`docs/equipe.md`](docs/equipe.md). **Preencha antes de enviar:** é a identificação que vincula a nota a cada integrante; basta um integrante para fazer o envio no Classroom.

## Links da entrega

| Item | Link |
|---|---|
| Repositório público | https://github.com/sabrinaRaianeL/qjrun-projeto1 |
| GitHub Projects (backlog) | **A PREENCHER** — crie o board conforme [`docs/backlog/README.md`](docs/backlog/README.md) e cole a URL aqui |
| Vídeo (até 5 min, Google Drive ou YouTube não listado) | **A PREENCHER** — acesso liberado |

## Artefatos

Tudo está na pasta [`docs/`](docs/):

| Artefato | Arquivo | O que contém |
|---|---|---|
| Identificação da equipe | [`equipe.md`](docs/equipe.md) | Nome completo, matrícula e turma de cada integrante |
| Documento de Visão | [`visao.md`](docs/visao.md) | Problema, solução, público-alvo, impacto e limites do produto |
| Entrevistas | [`entrevistas.md`](docs/entrevistas.md) | Roteiro e respostas com administrador, marketing e aluno |
| Personas | [`personas.md`](docs/personas.md) | Jailan, Milena e Lucas: objetivos e frustrações |
| Histórias de usuário | [`historias.md`](docs/historias.md) | 21 histórias (HU001–HU021) com critérios de aceitação |
| Story map | [`story-map.md`](docs/story-map.md) | Atividades, passos, dependências e 4 releases (MMF) |
| Protótipo | [`prototipo.md`](docs/prototipo.md) · [`prototipo/index.html`](docs/prototipo/index.html) | Wireframes e protótipo navegável em HTML/CSS/JS puro |
| Validação do protótipo | [`validacao-prototipo.md`](docs/validacao-prototipo.md) | 6 participantes, 6 tarefas, 94% de sucesso e ajustes aplicados |
| ADRs | [`adr/README.md`](docs/adr/README.md) | 8 decisões arquiteturais com contexto e consequências |
| Diagramas | [`diagrama.md`](docs/diagrama.md) | Casos de uso, classes, ER, sequência, estados e arquitetura (Mermaid) |
| Backlog | [`backlog/README.md`](docs/backlog/README.md) · [`backlog/issues.json`](docs/backlog/issues.json) | 21 issues, 26 labels, 4 milestones/sprints, campos MoSCoW/Size e script de importação |
| Definition of Ready | [`definition-of-ready.md`](docs/definition-of-ready.md) | Checklist para uma história entrar no fluxo |
| Definition of Done | [`definition-of-done.md`](docs/definition-of-done.md) | Checklist para código, documentação e board |

> Contagem correta: **21 histórias** (HU001 a HU021).

## Escopo planejado — features

| Release | Sprint | Nome | Histórias | Pontos |
|---|---|---|---|---|
| R1 | Sprint 1 | MVP — Acesso e planos | HU001–HU007 | 19 |
| R2 | Sprint 2 | Operação — Alunos e turmas | HU008–HU014, HU021 | 18 |
| R3 | Sprint 3 | Eventos e pagamentos | HU015–HU019 | 15 |
| R4 | Sprint 4 | Comunicação | HU020 | 3 |
| | | **Total** | **21 histórias** | **55 pontos** |

As features cobrem: cadastro e login com perfis, catálogo e versionamento de planos, gestão de alunos e turmas por nível (iniciante, médio, avançado), vínculo aluno–turma, cadastro de corridas, inscrição com controle de vagas, registro e histórico de pagamentos e notificações automáticas.

## Como navegar pelo protótipo

1. Abra [`docs/prototipo/index.html`](docs/prototipo/index.html) no GitHub e clique em **Raw**/baixe o arquivo; depois abra-o no navegador. Não precisa instalar nada.
2. Ou ative o GitHub Pages: **Settings → Pages → Deploy from a branch → `master` / `/docs`**. A URL será `https://sabrinaRaianeL.github.io/qjrun-projeto1/prototipo/`.
3. Use o menu lateral para trocar de tela. Os botões exibem mensagens simuladas — o protótipo valida fluxo e layout, não regras de negócio.

## Como publicar o backlog no GitHub

Passo a passo completo em [`docs/backlog/README.md`](docs/backlog/README.md). Resumo:

```powershell
$env:GITHUB_TOKEN = "ghp_seu_token"
python docs/backlog/criar_issues.py --dry-run
python docs/backlog/criar_issues.py
python docs/backlog/criar_issues.py   # seguro: não duplica issues existentes
```

Depois crie o **GitHub Projects** público com as colunas `Backlog`, `Ready`, `In Progress`, `Review`, `Done` e os campos **Épico, MoSCoW, Size e Sprint**, adicione as 21 issues e linkue a DoR e a DoD na descrição do board.

## Estrutura do repositório

```
qjrun-projeto1/
├── README.md                 # este índice
├── docs/
│   ├── equipe.md
│   ├── visao.md
│   ├── entrevistas.md
│   ├── personas.md
│   ├── historias.md
│   ├── story-map.md
│   ├── prototipo.md
│   ├── prototipo/index.html
│   ├── validacao-prototipo.md
│   ├── diagrama.md
│   ├── definition-of-ready.md
│   ├── definition-of-done.md
│   ├── adr/                  # 8 ADRs + índice
│   └── backlog/              # issues.json + script + passo a passo
└── src/                      # reservado para o Projeto II
```

## Checklist antes da entrega

- [ ] `docs/equipe.md` com nomes completos, matrículas e turmas.
- [ ] Link do GitHub Projects preenchido neste README.
- [ ] Link do vídeo preenchido neste README, com acesso liberado.
- [ ] Repositório e Projects públicos (testar em navegador anônimo).
- [ ] 21 issues no board com labels, milestones, estimativa e prioridade.
- [ ] Diagramas Mermaid renderizando corretamente no GitHub.
- [ ] Único envio no Classroom feito por um integrante.

> O repositório IFgram foi usado apenas como referência de estrutura e qualidade de documentação, não como fonte de conteúdo.
