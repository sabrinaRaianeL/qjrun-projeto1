# Backlog no GitHub — QJRun

Este diretório contém o backlog do projeto pronto para ser importado para o GitHub:

| Arquivo | Para que serve |
|---|---|
| [`issues.json`](issues.json) | Fonte de verdade das 21 histórias, 4 milestones, 15 labels e estimativas |
| [`criar_issues.py`](criar_issues.py) | Script que cria labels, milestones e issues pela API REST do GitHub |
| [`README.md`](README.md) | Este passo a passo |

> O repositório já existe: https://github.com/sabrinaRaianeL/qjrun-projeto1

## Visão geral do backlog

| Release | Milestone | Histórias | Pontos |
|---|---|---|---|
| R1 — MVP: Acesso e planos | R1 | HU001–HU007 | 19 |
| R2 — Operação: Alunos e turmas | R2 | HU008–HU014, HU021 | 18 |
| R3 — Eventos e pagamentos | R3 | HU015–HU019 | 15 |
| R4 — Comunicação | R4 | HU020 | 3 |
| **Total** | | **21 histórias** | **55 pontos** |

A rastreabilidade é: **Épico (label) → História (issue) → Release (milestone) → Entrega (board)**.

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

- cria as **15 labels** (épico, tipo, release e prioridade);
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
4. Adicione campos personalizados:
   - **Prioridade** (Alta, Média, Baixa);
   - **Estimativa** (número, em pontos de história);
   - **Épico** (texto ou seleção única).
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
- [ ] Cada issue tem título `HUxxx - ...`, critérios de aceitação, labels, milestone e prioridade.
- [ ] As 4 milestones aparecem com as histórias corretas.
- [ ] DoR e DoD estão linkadas no board e referenciadas no README.
- [ ] `docs/equipe.md` está com nomes completos, matrículas e turmas preenchidos.
- [ ] Link do vídeo (Google Drive ou YouTube não listado) inserido no README raiz com acesso liberado.

---

## Convenções das issues

**Título:** `HUxxx - Nome curto da história`

**Labels obrigatórias:** `tipo: história de usuário`, `épico: <nome>`, `release: R<n>`, `prioridade: <alta|média|baixa>`

**Milestone:** a release do [story map](../story-map.md).

**Corpo:** história no formato *Como / quero / para*, metadados (épico, release, estimativa, prioridade), critérios de aceitação e dependências.

## Relação com os artefatos

- Histórias completas: [`historias.md`](../historias.md)
- Sequenciamento e releases: [`story-map.md`](../story-map.md)
- Critérios para entrar no fluxo: [`definition-of-ready.md`](../definition-of-ready.md)
- Critérios para sair do fluxo: [`definition-of-done.md`](../definition-of-done.md)
- Decisão de usar GitHub Projects: [`adr/0007-github-projects-como-backlog.md`](../adr/0007-github-projects-como-backlog.md)
