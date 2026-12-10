# Diagramas: QJRun

Os diagramas abaixo usam [Mermaid](https://mermaid.js.org/), que é renderizado nativamente pelo GitHub. Eles traduzem as histórias de usuário em estrutura, comportamento e fluxos.

## 1. Casos de uso (por ator)

> Representado como fluxo porque o Mermaid não tem diagrama de casos de uso nativo.

```mermaid
flowchart LR
    ADM((Administrador))
    TRN((Personal Trainer))
    ALU((Aluno))

    subgraph Autenticação
        C1[HU001 Criar conta]
        C2[HU002 Login]
        C3[HU003 Logout]
    end
    subgraph Planos
        P1[HU004 Cadastrar]
        P2[HU005 Listar]
        P3[HU006 Editar]
        P4[HU007 Desativar]
        P5[HU008 Ver assinantes]
    end
    subgraph Alunos
        A1[HU009 Listar]
        A2[HU014 Vincular turma]
        A3[HU021 Desativar]
    end
    subgraph Turmas
        T1[HU010 Cadastrar]
        T2[HU011 Listar]
        T3[HU012 Editar]
        T4[HU013 Desativar]
    end
    subgraph Eventos
        E1[HU015 Cadastrar]
        E2[HU016 Consultar]
        E3[HU017 Inscrever-se]
    end
    subgraph Pagamentos
        PG1[HU018 Registrar]
        PG2[HU019 Consultar histórico]
    end
    subgraph Comunicação
        N1[HU020 Notificações]
    end

    ADM --> C2 & C3 & P1 & P3 & P4 & P5 & A1 & A2 & A3 & T1 & T3 & T4 & E1 & PG1 & PG2 & N1
    TRN --> C2 & C3 & P2 & A1 & T2 & E2 & N1
    ALU --> C1 & C2 & C3 & P2 & T2 & E2 & E3 & PG2 & N1
```

## 2. Diagrama de classes (domínio)

```mermaid
classDiagram
    class Usuario {
        +Long id
        +String nome
        +String cpf
        +String email
        +String senhaHash
        +Perfil perfil
        +Status status
        +LocalDateTime criadoEm
    }
    class Administrador {
        +gerenciarPlanos()
        +gerenciarTurmas()
        +registrarPagamento()
    }
    class PersonalTrainer {
        +acompanharTurma()
    }
    class Aluno {
        +String matricula
        +LocalDate nascimento
        +consultarHistorico()
        +inscreverSe()
    }
    class Plano {
        +Long id
        +String nome
        +String descricao
        +BigDecimal valorMensal
        +int duracaoMeses
        +int versao
        +Status status
    }
    class Turma {
        +Long id
        +String nome
        +Nivel nivel
        +LocalTime horarioInicio
        +LocalTime horarioFim
        +Status status
    }
    class Evento {
        +Long id
        +String nome
        +String descricao
        +LocalDateTime data
        +String local
        +BigDecimal valorInscricao
        +int vagas
        +Status status
    }
    class Inscricao {
        +Long id
        +Status status
        +LocalDateTime criadaEm
    }
    class Pagamento {
        +Long id
        +TipoPagamento tipo
        +BigDecimal valor
        +LocalDateTime data
        +Status status
    }
    class Notificacao {
        +Long id
        +String mensagem
        +boolean lida
        +LocalDateTime criadaEm
    }

    Usuario <|-- Administrador
    Usuario <|-- PersonalTrainer
    Usuario <|-- Aluno
    Plano "1" -- "0..*" Aluno : assinado por
    Turma "1" -- "0..*" Aluno : agrupa
    Aluno "1" -- "0..*" Inscricao : realiza
    Evento "1" -- "0..*" Inscricao : recebe
    Aluno "1" -- "0..*" Pagamento : possui
    Inscricao "1" -- "0..1" Pagamento : gera
    Usuario "1" -- "0..*" Notificacao : recebe
```

## 3. Modelo entidade-relacionamento

```mermaid
erDiagram
    USUARIO ||--o| ALUNO : "especializa"
    USUARIO ||--o{ NOTIFICACAO : "recebe"
    PLANO ||--o{ ALUNO : "assinado por"
    TURMA ||--o{ ALUNO : "agrupa"
    ALUNO ||--o{ INSCRICAO : "realiza"
    EVENTO ||--o{ INSCRICAO : "recebe"
    ALUNO ||--o{ PAGAMENTO : "possui"
    INSCRICAO ||--o| PAGAMENTO : "gera"

    USUARIO {
        long id PK
        string nome
        string cpf UK
        string email UK
        string senha_hash
        string perfil
        string status
    }
    ALUNO {
        long id PK
        long usuario_id FK
        string matricula UK
        date nascimento
        long plano_id FK
        long turma_id FK
    }
    PLANO {
        long id PK
        string nome
        string descricao
        decimal valor_mensal
        int duracao_meses
        int versao
        string status
    }
    TURMA {
        long id PK
        string nome
        string nivel
        time horario_inicio
        time horario_fim
        string status
    }
    EVENTO {
        long id PK
        string nome
        datetime data
        string local
        decimal valor_inscricao
        int vagas
        string status
    }
    INSCRICAO {
        long id PK
        long aluno_id FK
        long evento_id FK
        string status
        datetime criada_em
    }
    PAGAMENTO {
        long id PK
        long aluno_id FK
        long inscricao_id FK
        string tipo
        decimal valor
        datetime data
        string status
    }
    NOTIFICACAO {
        long id PK
        long usuario_id FK
        string mensagem
        boolean lida
        datetime criada_em
    }
```

## 4. Diagrama de sequência — Login (HU002)

```mermaid
sequenceDiagram
    participant U as Usuário
    participant F as Frontend
    participant A as API REST
    participant B as Banco de dados

    U->>F: Informa e-mail e senha
    F->>A: POST /auth/login
    A->>B: Busca usuário por e-mail
    B-->>A: Registro + senha criptografada
    A->>A: Compara hash e valida status ativo
    alt Credenciais inválidas ou conta inativa
        A-->>F: 401 + mensagem de erro
        F-->>U: Exibe erro no formulário
    else Credenciais válidas
        A-->>F: 200 + JWT (id, perfil) 
        F->>F: Armazena token localmente
        F-->>U: Redireciona para a home do perfil
    end
```

## 5. Diagrama de sequência — Inscrição com pagamento (HU017 + HU018)

```mermaid
sequenceDiagram
    participant AL as Aluno
    participant F as Frontend
    participant A as API REST
    participant B as Banco de dados
    participant AD as Administrador

    AL->>F: Seleciona evento e solicita inscrição
    F->>A: POST /eventos/{id}/inscricoes
    A->>B: Valida evento ativo, vagas e plano do aluno
    alt Sem vagas ou plano inativo
        A-->>F: 409 + motivo do bloqueio
        F-->>AL: Exibe mensagem informativa
    else Vaga disponível
        A->>B: Cria inscrição com status PENDENTE
        A-->>F: 201 + inscrição pendente
        F-->>AL: Confirma inscrição e informa pagamento pendente
        AD->>F: Registra pagamento da inscrição
        F->>A: POST /pagamentos
        A->>B: Grava pagamento e atualiza inscrição para CONFIRMADA
        A->>B: Cria notificação de confirmação
        A-->>F: 201 + pagamento registrado
    end
```

## 6. Diagrama de estados

```mermaid
stateDiagram-v2
    [*] --> Ativo: cadastro (HU004 / HU010 / HU015)
    Ativo --> Ativo: edição preserva registro (HU006 / HU012)
    Ativo --> Inativo: desativação lógica (HU007 / HU013)
    Inativo --> [*]
```

```mermaid
stateDiagram-v2
    [*] --> Pendente: inscrição criada (HU017)
    Pendente --> Confirmada: pagamento registrado (HU018)
    Pendente --> Cancelada: prazo expirado ou desistência
    Confirmada --> [*]
```

## 7. Arquitetura em camadas

```mermaid
flowchart TB
    UI["Frontend web responsivo<br/>Login, planos, turmas, alunos, eventos, pagamentos"] --> API[API REST]
    API --> AUTH["Autenticação JWT<br/>perfis: admin / trainer / aluno"]
    API --> DOM["Camada de domínio<br/>regras de negócio do clube"]
    DOM --> DB[(Banco de dados relacional)]
    DOM --> NOT[Serviço de notificações]
    NOT --> DB
```

## Relação com os artefatos

| Diagrama | Histórias relacionadas | Documento de origem |
|---|---|---|
| Casos de uso | HU001–HU021 | [`historias.md`](historias.md) |
| Classes e ER | Todas | [`visao.md`](visao.md) + [`historias.md`](historias.md) |
| Sequência de login | HU001, HU002 | ADR-0003 |
| Sequência de inscrição | HU015–HU020 | [`story-map.md`](story-map.md) |
| Arquitetura em camadas | Todas | ADR-0002 |
