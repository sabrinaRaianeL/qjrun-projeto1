# Protótipo: QJRun

Protótipo de baixa fidelidade das telas principais. Ele traduz as histórias de usuário em layout e navegação antes de qualquer código-fonte (que fica reservado para o Projeto II).

- **Protótipo navegável:** [`prototipo/index.html`](prototipo/index.html) — baixe o arquivo e abra no navegador, ou ative o GitHub Pages (`Settings → Pages → Deploy from a branch → master / docs`).
- **Wireframes abaixo:** visíveis diretamente no GitHub, sem precisar abrir o HTML.
- **Validação:** [`validacao-prototipo.md`](validacao-prototipo.md) — testes de usabilidade, resultados e ajustes aplicados.

## Princípios de design

1. **Mobile-first:** a entrevista com o aluno mostrou que ele acessa pelo navegador do celular; o menu vira faixa horizontal em telas pequenas.
2. **Navegação por perfil:** administrador vê gestão; aluno vê consulta e inscrição; personal trainer vê acompanhamento.
3. **Ações com confirmação clara:** desativar plano/turma/aluno e inscrever-se em evento sempre mostram o resultado da operação.
4. **Estados visíveis:** `Ativo`, `Inativo`, `Pendente`, `Confirmada` aparecem como badges coloridos.
5. **Mesmo vocabulário dos artefatos:** nome, nível, matrícula, plano, turma, vagas e status.

## Mapa de navegação

```mermaid
flowchart TD
    L[Login HU002] --> D[Dashboard Administrador]
    L --> C[Cadastro HU001]
    C --> L
    D --> P[Planos HU004-HU007]
    D --> A[Alunos HU008/HU009/HU014/HU021]
    D --> T[Turmas HU010-HU013]
    D --> E[Eventos HU015-HU017]
    D --> PG[Pagamentos HU018/HU019]
    D --> N[Notificações HU020]
    P --> Sair[Logout HU003]
    A --> Sair
    T --> Sair
    E --> Sair
    PG --> Sair
    N --> Sair
    Sair --> L
```

## Wireframes

### Login (HU002)

```
+------------------------------------------+
|              QJRUN                       |
|   Gestão de clube de corrida             |
|                                          |
|   E-mail  [________________________]     |
|   Senha   [________________________]     |
|   [ Entrar ]                             |
|                                          |
|   Ainda não tem conta? [Cadastrar-se]    |
+------------------------------------------+
```

### Cadastro (HU001)

```
+------------------------------------------+
|        Criar conta no QJRun              |
|                                          |
| Nome completo [______________________]   |
| CPF           [______________________]   |
| E-mail        [______________________]   |
| Senha (min. 8 caracteres) [__________]   |
| Telefone (opcional)       [__________]   |
|                                          |
| [ ] Sou aluno: data de nascimento [__]   |
|                 plano ativo [▼]          |
|                                          |
| [ Cadastrar ]        [ Voltar ao login ] |
+------------------------------------------+
```

### Dashboard do administrador

```
+--------------------------------------------------------------+
| QJRUN        Planos | Alunos | Turmas | Eventos | Pagamentos |
|                                    Notificações (3) | Sair   |
+--------------------------------------------------------------+
| Visão geral do clube                                         |
| +----------+ +----------+ +----------+ +----------+          |
| | Alunos   | | Planos   | | Turmas   | | Eventos  |          |
| |   42     | |    3     | |    4     | |    2     |          |
| +----------+ +----------+ +----------+ +----------+          |
|                                                              |
| Próximos eventos                     Ações rápidas            |
| - Corrida 5km ... 12/12  [ ver ]     [ Novo plano ]           |
| - Treino especial ... 18/12 [ ver ]  [ Nova turma ]           |
+--------------------------------------------------------------+
```

### Planos (HU004–HU007)

```
+--------------------------------------------------------------+
| Planos de mensalidade                       [+ Novo plano]    |
+--------------------------------------------------------------+
| Nome       | Descrição      | Valor  | Duração | Status | Ações|
|------------+----------------+--------+---------+--------+------|
| Básico     | 2 treinos/sem  | R$ 89  | 12 meses| Ativo  | ✎  ⊘ |
| Intermediário | 3 treinos  | R$ 129 | 12 meses| Ativo  | ✎  ⊘ |
| Premium    | ilimitado      | R$ 189 | 6 meses | Ativo  | ✎  ⊘ |
| Antigo     | plano antigo   | R$ 69  | 12 meses| Inativo| —    |
+--------------------------------------------------------------+
| ✎ Editar cria nova versão (ADR 0005) · ⊘ Desativa (ADR 0004) |
+--------------------------------------------------------------+
```

### Turmas (HU010–HU013)

```
+--------------------------------------------------------------+
| Turmas de treino                            [+ Nova turma]    |
+--------------------------------------------------------------+
| Nome        | Nível     | Início | Término | Alunos | Status |
|-------------+-----------+--------+---------+--------+--------|
| Manhã A     | Iniciante | 06:00  | 07:00   |   12   | Ativo  |
| Tarde B     | Médio     | 17:00  | 18:00   |    8   | Ativo  |
| Noite C     | Avançado  | 19:00  | 20:30   |   10   | Ativo  |
+--------------------------------------------------------------+
| Desativar só se a contagem de alunos for 0 (HU013)           |
+--------------------------------------------------------------+
```

### Alunos (HU008, HU009, HU014, HU021)

```
+--------------------------------------------------------------+
| Alunos                                       [ Exportar ]     |
+--------------------------------------------------------------+
| Nome | Matrícula | Plano | Turma | Status | Ações             |
|------+-----------+-------+-------+--------+-------------------|
| Ana  | 2026001   | Básico| ManhãA| Ativo  | [Vincular] [Desativar] |
| Bruno| 2026002   | Premium| —    | Ativo  | [Vincular] [Desativar] |
+--------------------------------------------------------------+
| Filtro por plano (HU008) · Desativar = exclusão lógica       |
+--------------------------------------------------------------+
```

### Eventos (HU015–HU017)

```
+--------------------------------------------------------------+
| Próximas corridas e eventos                  [+ Novo evento]  |
+--------------------------------------------------------------+
| Corrida 5km — Praça Central                                  |
| 12/12/2026 08:00 · R$ 30 · 12 vagas restantes de 50          |
| [ Inscrever-se ]   ← aluno · cria inscrição PENDENTE (HU017) |
+--------------------------------------------------------------+
| Treino especial — Parque do Povo                             |
| 18/12/2026 06:30 · Gratuito · 20 vagas restantes de 30       |
| [ Inscrever-se ]                                             |
+--------------------------------------------------------------+
```

### Pagamentos (HU018, HU019)

```
+--------------------------------------------------------------+
| Pagamentos                                    [+ Registrar]    |
+--------------------------------------------------------------+
| Data       | Aluno | Tipo        | Valor | Status             |
|------------+-------+-------------+-------+--------------------|
| 10/12/2026 | Ana   | Mensalidade | R$ 89 | Pago               |
| 09/12/2026 | Bruno | Inscrição   | R$ 30 | Pago → Confirmada  |
| 08/12/2026 | Ana   | Inscrição   | R$ 30 | Pendente           |
+--------------------------------------------------------------+
| Aluno vê apenas os seus · Admin vê todos                     |
+--------------------------------------------------------------+
```

### Notificações (HU020)

```
+--------------------------------------------------------------+
| Notificações                     [3 não lidas] [Marcar lidas] |
+--------------------------------------------------------------+
| ● Sua inscrição na Corrida 5km foi confirmada.     10/12     |
| ● Sua mensalidade vence em 5 dias.                 09/12     |
| ● Você foi vinculado à turma Manhã A.              08/12     |
|   Aviso de treino especial lido em 01/12                     |
+--------------------------------------------------------------+
```

## Rastreabilidade HU × tela

| Tela | Histórias |
|---|---|
| Login / Cadastro / Logout | HU001, HU002, HU003 |
| Planos | HU004, HU005, HU006, HU007, HU008 |
| Alunos | HU009, HU014, HU021 |
| Turmas | HU010, HU011, HU012, HU013 |
| Eventos | HU015, HU016, HU017 |
| Pagamentos | HU018, HU019 |
| Notificações | HU020 |

> As ações do protótipo são simuladas: elas exibem uma mensagem, pois o objetivo aqui é validar fluxo e layout, não implementar regras de negócio.
