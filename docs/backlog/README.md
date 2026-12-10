# Backlog no GitHub — QJRun

Este diretório contém o backlog do projeto pronto para ser importado para o GitHub:

| Arquivo | Para que serve |
|---|---|
| [`issues.json`](issues.json) | Fonte de verdade das 21 histórias, 4 milestones, 26 labels e campos do board (MoSCoW, Size, Sprint) |
| [`criar_issues.py`](criar_issues.py) | Script que cria labels, milestones e issues pela API REST do GitHub |
| [`README.md`](README.md) | Este passo a passo |

> O repositório já existe: https://github.com/sabrinaRaianeL/qjrun-projeto1

## Visão geral do backlog

| Release | Milestone | Sprint | Histórias | Pontos | MoSCoW |
|---|---|---|---|---|---|
| R1 — MVP: Acesso e planos | R1 | Sprint 1 | HU001–HU007 | 19 | Must |
| R2 — Operação: Alunos e turmas | R2 | Sprint 2 | HU008–HU014, HU021 | 18 | Must / Could |
| R3 — Eventos e pagamentos | R3 | Sprint 3 | HU015–HU019 | 15 | Must / Should |
| R4 — Comunicação | R4 | Sprint 4 | HU020 | 3 | Could |
| **Total** | | **4 sprints** | **21 histórias** | **55 pontos** | |

A rastreabilidade é: **Épico (label) → História (issue) → Release (milestone) → Sprint (iteration) → Entrega (board)**.

---

## Passo a passo — como publicar o backlog

### 1. Conferir o repositório

1. Abra https://github.com/sabrinaRaianeL/qjrun-projeto1.
2. Confirme que ele está **público** (botão *Public* ao lado do nome).
3. Confirme que a pasta `docs/` está com todos os artefatos (visão, entrevistas, personas, histórias, story map, protótipo, ADRs, diagramas, DoR, DoD e este backlog).

### 2. Criar o token de acesso (uma vez)

1. GitHub → avatar → **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)**.
2. **Generate new token (classic)**.
3. Dê um nome (ex.: `qjrun-backlog`) e marque o escopo **repo** (ou, em *fine-grained tokens*, dê acesso de **Issues: write** e **Metadata: read** apenas a este repositório).
4. Defina expiração curta e **copie o token** — ele aparece só uma vez.

> No Windows PowerShell: `$env:GITHUB_TOKEN = "ghp_seu_token"`
> No Git Bash / Linux / macOS: `export GITHUB_TOKEN=ghp_seu_token`

### 3. Testar e importar as issues

Na raiz do repositório:

```powershell
python docs/backlog/criar_issues.py --dry-run
python docs/backlog/criar_issues.py
```

O `--dry-run` apenas lista o que será criado; não envia nada. A execução real:

- cria as **26 labels** (épico, tipo, release, prioridade, MoSCoW, Size e Sprint);
- cria as **4 milestones** (R1 a R4);
- cria as **21 issues** com história, critérios de aceitação, estimativa e dependências.

O script é **idempotente**: se rodar de novo, pula o que já existe (compara títulos). Ao final, apague o token da variável de ambiente:

```powershell
Remove-Item Env:GITHUB_TOKEN
```

**Alternativa sem token:** abra `issues.json`, copie o campo `body` de cada item e cole em *New issue* no GitHub, aplicando as labels e a milestone indicadas.

### 4. Criar o GitHub Projects

1. No repositório, aba **Projects** → **New project** → modelo **Board** → nome `QJRun — Backlog`.
2. Visibilidade: **Public** (a entrega pede link do GitHub Projects da equipe).
3. Configure as colunas (status): `Backlog`, `Ready`, `In Progress`, `Review`, `Done`.
4. Adicione os campos personalizados abaixo (os valores de cada história já estão em `issues.json`):

   | Campo | Tipo | Valores |
   |---|---|---|
   | **Épico** | Single select | Autenticação, Planos, Alunos, Turmas, Eventos, Pagamentos, Comunicação |
   | **MoSCoW** | Single select | Must, Should, Could |
   | **Size** | Single select | XP (1 pt), P (2), M (3), G (5), GG (8) |
   | **Sprint** | Iteration | Sprint 1, Sprint 2, Sprint 3, Sprint 4 |
   | **Prioridade** | Single select | Alta, Média, Baixa |
   | **Estimativa** | Number | pontos de história (1, 2, 3, 5, 8) |

   equivalência de Size: 1 ponto = XP · 2 = P · 3 = M · 5 = G · 8 = GG.
   As labels `moscow: ...`, `size: ...` e `sprint: ...` já vêm preenchidas nas issues, então o board pode ser conferido mesmo antes de configurar os campos.
5. Em **Settings → About/Description**, cole os links das definitions:
   - https://github.com/sabrinaRaianeL/qjrun-projeto1/blob/master/docs/definition-of-ready.md
   - https://github.com/sabrinaRaianeL/qjrun-projeto1/blob/master/docs/definition-of-done.md
6. Adicione as issues ao board: em *Add item*, busque `HU0` e selecione as 21 issues; mova todas para `Backlog`.

### 5. Organizar o fluxo de trabalho

| Coluna | Entrada | Saída |
|---|---|---|
| **Backlog** | Todas as issues importadas | Passa para `Ready` quando atende a [DoR](../definition-of-ready.md) |
| **Ready** | História revisada, estimada e com dependências claras | Passa para `In Progress` quando alguém assume |
| **In Progress** | Desenvolvimento em andamento | Passa para `Review` ao abrir PR |
| **Review** | PR aberto ou artefato em segunda leitura | Passa para `Done` ao cumprir a [DoD](../definition-of-done.md) |
| **Done** | Critérios aceitos | Última coluna; nunca volta sem justificativa |

Marque na descrição do board a regra: **WIP limit de 2** em `In Progress` e `Review`, para evitar multitarefa.

### 6. Verificação final antes da entrega

- [ ] Link do repositório público abre em navegador anônimo.
- [ ] Link do GitHub Projects abre em navegador anônimo e mostra as 21 issues.
- [ ] Cada issue tem título `HUxxx - ...`, critérios de aceitação, labels, milestone, prioridade, MoSCoW, Size e Sprint.
- [ ] As 4 milestones aparecem com as histórias corretas.
- [ ] DoR e DoD estão linkadas no board e referenciadas no README.
- [ ] `docs/equipe.md` está com nomes completos, matrículas e turmas preenchidos.
- [ ] Link do vídeo (Google Drive ou YouTube não listado) inserido no README raiz com acesso liberado.

---

## Convenções das issues

**Título:** `HUxxx - Nome curto da história`

**Labels obrigatórias:** `tipo: história de usuário`, `épico: <nome>`, `release: R<n>`, `prioridade: <alta|média|baixa>`, `moscow: <must|should|could>`, `size: <XP|P|M|G|GG>`, `sprint: <1|2|3|4>`

**Milestone:** a release do [story map](../story-map.md). **Sprint:** a iteração correspondente à release.

**Corpo:** história no formato *Como / quero / para*, metadados (épico, release, estimativa, prioridade), critérios de aceitação e dependências.

## Relação com os artefatos

- Histórias completas: [`historias.md`](../historias.md)
- Sequenciamento e releases: [`story-map.md`](../story-map.md)
- Critérios para entrar no fluxo: [`definition-of-ready.md`](../definition-of-ready.md)
- Critérios para sair do fluxo: [`definition-of-done.md`](../definition-of-done.md)
- Decisão de usar GitHub Projects: [`adr/0007-github-projects-como-backlog.md`](../adr/0007-github-projects-como-backlog.md)
