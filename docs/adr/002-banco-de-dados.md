# ADR 002: Persistência de dados do QJRun

- **Status:** Aceito
- **Data:** 05/10/2026
- **Decisores:** Danilo Tenório, Sabrina Raiane

---

## Contexto

Com a API em Spring Boot definida ([ADR 001](001-escolha-de-stack.md)), o grupo precisou escolher onde gravar os dados do clube. As entidades implementadas mostram o tipo de informação envolvida: `Usuario` (com herança para `Administrador` e `Aluno`), `Plano`, `Turma`, `Evento`, `Inscricao` e `Pagamento`.

Esses objetos carregam valores monetários em `BigDecimal`, datas e horários, enumerações de perfil/nível/status e um campo `pixCopiaECola` com o código de pagamento. Além disso, alunos são vinculados a plano e turma, e pagamentos podem se referir a um plano ou a uma inscrição.

O volume previsto é o de um clube local, executado inicialmente em uma instância PostgreSQL na própria máquina de desenvolvimento (`jdbc:postgresql://localhost:5432/qjrun`).

---

## Decisão

Usar **PostgreSQL** com o driver oficial `org.postgresql`, acessado por **Spring Data JPA/Hibernate** com o dialeto `PostgreSQLDialect`.

Nesta etapa o esquema é criado e atualizado pelo próprio Hibernate (`spring.jpa.hibernate.ddl-auto=update`). A adoção de **Flyway** para versionar migrações fica registrada como evolução desejada, ainda não aplicada no repositório.

---

## Alternativas consideradas

### PostgreSQL vs. MySQL/MariaDB

- **PostgreSQL** foi escolhido pelo suporte nativo no ambiente de desenvolvimento usado pelo grupo, pela compatibilidade com o dialeto do Hibernate e por recursos como tipos avançados e índices parciais, úteis quando uma regra vale só para registros ativos.
- **MySQL/MariaDB** não traria benefício concreto às entidades atuais e não é a opção com que o time mais trabalhou.

### JPA/Hibernate vs. SQL puro com JDBC

- **JPA/Hibernate** foi adotado porque o modelo tem herança (`Usuario` → `Aluno`/`Administrador`) e vários relacionamentos (`@ManyToOne`, `@OneToMany`, `@ManyToMany`), que o mapeamento resolve sem repetir SQL.
- **JDBC puro** exigiria escrever manualmente o mapeamento de cada entidade e o carregamento dos relacionamentos, custo alto para a equipe.

### Esquema gerado pelo Hibernate vs. migrações versionadas

- **Hibernate `ddl-auto=update`** está em uso porque permite evoluir as entidades enquanto as regras de negócio ainda estão sendo definidas.
- **Flyway** foi avaliado desde agora, mas exigiria escrever e manter scripts SQL paralelos às classes; por isso foi adiado. A troca deve acontecer antes da publicação, para que alterações no banco passem a ser rastreáveis.

---

## Modelo de dados resumido

```
usuarios               id, nome, cpf (unique), email (unique), senha,
                       telefone, ativo, perfilAcesso
  ├── administradores  usuario_id (PK/FK) — dono de planos e eventos
  └── alunos           usuario_id (PK/FK), matricula (unique), dataNascimento,
                       plano_id (FK), turma_id (FK)

planos                 id, tipo, descricao, preco, duracaoMeses, ativo,
                       administrador_id (FK)
turmas                 id, nome, nivelTurma, horarioInicio, horarioTermino, ativo
eventos                id, nome, descricao, local, data, horario, vagas,
                       valor, ativo, administrador_id (FK)
evento_aluno           evento_id (FK), aluno_id (FK)
inscricoes             id, status, dataInscricao, ativo, aluno_id (FK), evento_id (FK)
pagamentos             id, valor, referencia, vencimento, dataPagamento, status,
                       pixCopiaECola, tipoPagamento, aluno_id (FK),
                       plano_id (FK, opcional), inscricao_id (FK, opcional)
```

A herança de `Usuario` usa a estratégia `JOINED`: os dados comuns ficam em `usuarios` e as colunas específicas nas tabelas `alunos` e `administradores`.

---

## Consequências

**Positivas:**
- Chaves estrangeiras e restrições `nullable = false` protegem os relacionamentos mesmo se alguma validação da API falhar.
- `BigDecimal` para `preco` e `valor` evita erros de arredondamento em mensalidades e inscrições.
- Enumerações mapeadas como `STRING` deixam `perfilAcesso`, `nivelTurma`, `status` e `tipoPagamento` legíveis no banco.
- `pixCopiaECola` comporta o código gerado pelo gateway sem exigir tabela auxiliar.

**Negativas / Riscos:**
- A senha do banco está em `application.properties`, no repositório.
- Com `ddl-auto=update`, uma alteração de entidade pode modificar colunas sem registro do que mudou.
- `cpf` e `email` são únicos em toda a tabela, mesmo para usuários inativos, o que pode bloquear um recadastro.
- `pagamentos` aceita `plano_id` e `inscricao_id` opcionais ao mesmo tempo; sem validação, uma cobrança pode ficar sem origem clara.
- `evento_aluno` e `inscricoes` registram a mesma participação em lugares diferentes, o que pode divergir.

**Como mitigar:**
- Mover credenciais para variáveis de ambiente antes de publicar a API.
- Introduzir Flyway com um script inicial e desligar a atualização automática do esquema.
- Validar no serviço de pagamentos se exatamente uma das origens (`plano` ou `inscricao`) foi informada.
- Definir qual das duas tabelas de inscrição é a fonte oficial e alinhar os serviços a ela.

---

## Revisão

Revisar antes da publicação, quando as migrações Flyway entrarem, e sempre que o volume de alunos ou a quantidade de integrações externas crescer. Mudanças pontuais de coluna continuam sendo feitas nas entidades e não exigem um novo ADR.
