# Story Map: QJRun

## Visão do produto

Uma aplicação web que centraliza a gestão administrativa e esportiva do clube de corrida: alunos, planos, turmas, pagamentos, eventos e comunicação em um único lugar.

## Atores

| Ator | Interesse principal |
|---|---|
| **Administrador** | Cadastrar planos/turmas/eventos, acompanhar alunos, registrar pagamentos |
| **Personal Trainer** | Acompanhar alunos e turmas segmentadas por nível |
| **Aluno / Atleta** | Ver treinos, pagamentos e eventos; inscrever-se em corridas |

## Mapa de atividades, passos e histórias

Cada linha é uma **atividade** do usuário. As colunas mostram os **passos** na ordem em que ocorrem e as histórias de usuário (HU) que os suportam.

| Atividade | Passo 1 | Passo 2 | Passo 3 | Passo 4 |
|---|---|---|---|---|
| **1. Acessar o sistema** | Criar conta — HU001 | Entrar — HU002 | Sair — HU003 | — |
| **2. Gerenciar planos** | Cadastrar — HU004 | Listar — HU005 | Editar (nova versão) — HU006 | Desativar — HU007 |
| **3. Acompanhar alunos** | Listar — HU009 | Ver alunos de um plano — HU008 | Vincular à turma — HU014 | Desativar — HU021 |
| **4. Organizar turmas** | Cadastrar — HU010 | Listar — HU011 | Editar — HU012 | Desativar — HU013 |
| **5. Participar de eventos** | Cadastrar evento — HU015 | Consultar eventos e vagas — HU016 | Inscrever-se — HU017 | — |
| **6. Acompanhar pagamentos** | Registrar pagamento — HU018 | Consultar histórico — HU019 | — | — |
| **7. Receber comunicações** | Visualizar notificações — HU020 | — | — | — |

### Representação visual

```mermaid
flowchart LR
    A[1. Acessar] --> B[2. Planos] --> C[3. Alunos] --> D[4. Turmas] --> E[5. Eventos] --> F[6. Pagamentos] --> G[7. Notificações]
    A --- HU001 & HU002 & HU003
    B --- HU004 & HU005 & HU006 & HU007
    C --- HU008 & HU009 & HU014 & HU021
    D --- HU010 & HU011 & HU012 & HU013
    E --- HU015 & HU016 & HU017
    F --- HU018 & HU019
    G --- HU020
```

## Cortes de release (MMF — Minimum Marketable Feature)

Os cortes são horizontais: cada release entrega um pedaço vertical de valor para o usuário, não uma camada técnica.

| Release | Sprint | Nome | Histórias | Valor entregue | MoSCoW predominante |
|---|---|---|---|---|---|
| **R1** | Sprint 1 | MVP — Acesso e planos | HU001 a HU007 | Conta com perfil, login/logout e catálogo de planos de mensalidade | Must |
| **R2** | Sprint 2 | Operação — Alunos e turmas | HU008, HU009, HU010 a HU014, HU021 | Gestão completa de alunos e turmas por nível, com vínculo e desativação | Must (HU021 é Could) |
| **R3** | Sprint 3 | Eventos e pagamentos | HU015 a HU019 | Inscrição em corridas com controle de vagas e registro/consulta de pagamentos | Should (HU017 é Must) |
| **R4** | Sprint 4 | Comunicação | HU020 | Notificações automáticas sobre treinos, vencimentos e inscrições | Could |

A ordem segue o valor de negócio: R1 é a base (sem autenticação e planos não há cadastro nem cobrança); R2 ataca o gargalo operacional confirmado nas entrevistas; R3 fecha o fluxo de receita e substitui planilhas e comprovantes; R4 automatiza a comunicação que hoje se perde no grupo.

## Dependências entre histórias

| História | Depende de | Motivo |
|---|---|---|
| HU001 (cadastro) | HU004 (planos) | O cadastro de aluno exige a seleção de um plano ativo, exceto a primeira conta (administrador) |
| HU002 (login) | HU001 | Precisa de um usuário cadastrado |
| HU008 (alunos por plano) | HU001 + HU004 | Precisa de planos e alunos vinculados a eles |
| HU014 (vincular aluno) | HU009 + HU010 | Precisa de alunos e turmas cadastradas |
| HU017 (inscrição) | HU016 + HU001 | Só inscreve quem tem conta e vê o evento |
| HU018 (pagamento) | HU017 | Pagamento de inscrição depende da inscrição; pagamento de mensalidade depende do plano |
| HU020 (notificações) | HU004 + HU010 + HU015 | Eventos que disparam notificações: vencimento, treino e abertura de inscrições |

## Priorização

A ordem do backlog segue a regra: **R1 → R2 → R3 → R4**, com as histórias de cada release ordenadas pela dependência acima. Dentro de um release, histórias de listagem/consulta vêm depois das de cadastro correspondentes, pois precisam de dados para serem demonstradas.

> As histórias HU014 a HU021 são complementares e estão documentadas em [`historias.md`](historias.md#histórias-complementares).
