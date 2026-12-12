# QJRun: Sistema de Gestão para Clube de Corrida · Projeto I · ADS · IFPB Campus Monteiro

Este repositório reúne a documentação de planejamento, descoberta, arquitetura e backlog do sistema **QJRun**, desenvolvida para a disciplina **Projeto I** do curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) do IFPB Campus Monteiro.

--- 

## Equipe

| Integrante | Matrícula |
|------------|-----------|
| Danilo Caboclo Tenorio da Silva | 202015020027 |
| Sabrina Raiane Lima Barbosa | 202315020017 |

---

## Sobre o QJRun

O **QJRun** é uma plataforma web para gestão operacional e financeira de um clube de corrida, atendendo aos perfis de **Administrador** e **Aluno**. O sistema centraliza o cadastro de atletas, contratação e alteração de planos de mensalidade, organização de turmas por nível de treino, inscrições em eventos e controle de cobranças com geração de Pix.

O problema, o público-alvo e os épicos do projeto estão detalhados no [Documento de Visão](docs/visao.md).

---

## Índice de artefatos

### Fase 1: Descoberta

| Artefato | Arquivo |
|----------|---------|
| Documento de Visão | [docs/visao.md](docs/visao.md) |
| Personas | [docs/personas.md](docs/personas.md) |
| Entrevistas | [docs/entrevistas.md](docs/entrevistas.md) |

### Fase 2: Definição

| Artefato | Arquivo |
|----------|---------|
| Histórias de Usuário | [docs/historias.md](docs/historias.md) |
| Story Map | [docs/story-map.md](docs/story-map.md) |
| Validação do Protótipo | [docs/prototipo.md](docs/prototipo.md) |

### Fase 3: Decisão Técnica

| Artefato | Arquivo |
|----------|---------|
| ADR 001: Escolha de Stack | [docs/adr/001-escolha-de-stack.md](docs/adr/001-escolha-de-stack.md) |
| ADR 002: Banco de Dados | [docs/adr/002-banco-de-dados.md](docs/adr/002-banco-de-dados.md) |

### Fase 4: Backlog Final

| Artefato | Arquivo / Link |
|----------|----------------|
| Definition of Ready | [docs/definition-of-ready.md](docs/definition-of-ready.md) |
| Definition of Done | [docs/definition-of-done.md](docs/definition-of-done.md) |
| GitHub Projects (board) | [Acessar board](https://github.com/users/sabrinaRaianeL/projects/1) |

---

## Estrutura do repositório

```
docs/
  ├── visao.md                     # Documento de Visão do produto
  ├── personas.md                  # Personas do projeto (Administrador e Aluno)
  ├── entrevistas.md               # Entrevistas com usuários
  ├── historias.md                 # Histórias de usuário organizadas por épico (HU001 a HU026)
  ├── story-map.md                 # Link para o Story Map no Miro + definição do MVP
  ├── prototipo.md                 # Protótipo interativo do sistema
  ├── definition-of-ready.md       # Critérios de Definition of Ready (DoR)
  ├── definition-of-done.md        # Critérios de Definition of Done (DoD)
  └── adr/
       ├── 001-escolha-de-stack.md # ADR sobre a stack tecnológica
       └── 002-banco-de-dados.md   # ADR sobre o banco de dados
README.md                          # Este arquivo
```

---

## GitHub Projects

O backlog completo do projeto (26 histórias de usuário distribuídas em 4 sprints) está organizado no GitHub Projects:  
**[Acessar board](https://github.com/users/sabrinaRaianeL/projects/1)**

O board utiliza os seguintes campos customizados:

| Campo | Tipo | Valores |
|-------|------|---------|
| Épico | Single select | Autenticação, Planos, Alunos, Turmas, Eventos, Pagamentos |
| MoSCoW | Single select | Must, Should, Could, Won't |
| Size | Single select | P, M, G, GG |
| Sprint | Single select | Sprint 1, Sprint 2, Sprint 3, Sprint 4 |
