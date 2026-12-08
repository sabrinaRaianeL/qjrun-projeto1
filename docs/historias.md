# Histórias de Usuário: QJRun

As histórias estão organizadas por épico. Cada história tem critérios de aceitação que definem quando ela pode ser considerada concluída.

---

## Autenticação  

### HU001: Cadastro de conta  

**Como** participante do clube de corrida,  
**quero** criar uma conta na plataforma informando meus dados pessoais,  
**para** acessar o QJRun conforme o meu perfil no clube.

**Critérios de aceitação:**
- O formulário solicita nome completo, CPF, e-mail, senha e telefone (opcional)
- O sistema valida se o CPF e o e-mail já estão cadastrados no banco de dados
- Caso ainda não exista nenhum usuário cadastrado no sistema, a primeira conta é criada como **Administrador**
- Para os demais cadastros, a conta é criada como **Aluno**, exigindo também a data de nascimento e a seleção de um plano ativo, além de gerar uma matrícula única
- A senha deve ter no mínimo 8 caracteres e ser armazenada de forma criptografada
- A conta é iniciada com status ativo e, após o cadastro, o usuário é redirecionado para a tela de login
