# Story Map: QJRun

## Acesso ao mapa

O story map completo está no Miro:  
**[Acessar no Miro →](https://miro.com/app/board/uXjVEEYfhQM=/?share_link_id=347322043123)**

---

## Estrutura do mapa

O mapa está organizado em 3 linhas:

| Linha | O que representa |
|-------|-----------------|
| **Atividades** (linha do topo) | O que o usuário faz em alto nível |
| **Tarefas** (linha do meio) | As ações específicas dentro de cada atividade |
| **Histórias** (linhas abaixo) | As histórias de usuário, ordenadas por prioridade de cima para baixo |

---

## Atividades mapeadas

1. **Acessar a plataforma**: Criar conta, fazer login e encerrar sessão
2. **Gerenciar planos**: Cadastrar, listar, editar, desativar, consultar assinantes e escolher/alterar plano
3. **Acompanhar alunos**: Listar alunos cadastrados
4. **Organizar turmas**: Cadastrar, listar, editar, desativar, visualizar integrantes, vincular e remover alunos
5. **Gerenciar e participar de eventos**: Cadastrar, listar ativos e acompanhar inscrições, editar, inscrever-se, cancelar inscrição e desativar evento
6. **Controlar pagamentos**: Listar pagamentos do clube, consultar faturas/código Pix e confirmar pagamentos

---

## Definição do MVP

O MVP do QJRun cobre o fluxo operacional essencial para que o administrador cadastre a estrutura básica do clube (planos e turmas) e o aluno consiga se matricular, visualizar seu plano/turma e acompanhar suas cobranças.

**Histórias incluídas no MVP:**

| História | Descrição |
|----------|-----------|
| HU001 | Cadastro de conta |
| HU002 | Login |
| HU003 | Logout |
| HU004 | Cadastrar plano de mensalidade |
| HU005 | Listar planos de mensalidade |
| HU009 | Escolher ou alterar plano de mensalidade |
| HU010 | Listar alunos cadastrados |
| HU011 | Cadastrar turma |
| HU012 | Listar turmas |
| HU016 | Vincular aluno a uma turma |
| HU024 | Listar pagamentos |
| HU025 | Consultar faturas e código Pix |
| HU026 | Confirmar pagamento |

**Histórias fora do MVP (incremento seguinte):**

| História | Descrição |
|----------|-----------|
| HU006 | Editar plano de mensalidade |
| HU007 | Desativar plano de mensalidade |
| HU008 | Listar alunos vinculados a um plano |
| HU013 | Editar turma |
| HU014 | Desativar turma |
| HU015 | Visualizar alunos vinculados a uma turma |
| HU017 | Remover aluno de uma turma |
| HU018 | Cadastrar evento |
| HU019 | Listar eventos ativos e acompanhar inscrições |
| HU020 | Editar evento |
| HU021 | Inscrever-se em um evento |
| HU022 | Cancelar inscrição em um evento |
| HU023 | Desativar evento |

---

## Critério de MVP

O MVP foi definido com base na pergunta:

> *"Qual é o fluxo mínimo indispensável para colocar esse sistema em operação e gerar valor imediato para administradores e alunos?"*

A resposta foi: **estruturar planos e turmas, permitir que o aluno escolha ou altere seu plano de mensalidade, vincular atletas nas suas devidas turmas e controlar as mensalidades.** Funcionalidades de manutenção (edição e desativação de registros, consulta detalhada de vínculos) e o módulo de eventos especiais ficam para o incremento seguinte.
