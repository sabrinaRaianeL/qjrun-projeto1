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

---

### HU002: Login

**Como** usuário cadastrado,  
**quero** fazer login utilizando meu e-mail e senha,  
**para** acessar as funcionalidades do QJRun de acordo com o meu perfil.  

**Critérios de aceitação:**  
- O sistema valida se o e-mail existe e se a senha corresponde à senha criptografada no banco de dados
- Usuários com conta desativada são impedidos de realizar login
- Em caso de credenciais inválidas, o sistema exibe mensagem de erro informando se o erro é referente ao e-mail ou senha
- Após login bem-sucedido, a API retorna um token JWT com os dados de autenticação e perfil do usuário
- O usuário é redirecionado para a página inicial correspondente ao seu perfil de acesso

---

### HU003: Logout

**Como** usuário autenticado,  
**quero** encerrar minha sessão na plataforma,  
**para** sair da minha conta com segurança.

**Critérios de aceitação:**
- O botão de sair (logout) está acessível no menu de navegação em qualquer página autenticada
- Ao clicar no botão "Sair" o token JWT e os dados da sessão do usuário são removidos do armazenamento local do navegador
- Após o logout, o usuário é redirecionado para a tela de login
- Tentativas de acessar rotas protegidas após o logout exigem nova autenticação

---

## Gestão de Planos

### HU004: Cadastrar plano de mensalidade

**Como** administrador do clube de corrida,  
**quero** cadastrar planos de mensalidade,  
**para** disponibilizar opções de assinatura aos alunos do QJRun.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode cadastrar planos
- O formulário exige nome do plano, descrição, valor mensal e duração (em meses)
- O valor do plano deve ser maior que zero
- Todo plano cadastrado é iniciado com status ativo
- Após o cadastro, o plano passa a aparecer na listagem de planos ativos

---

### HU005: Listar planos de mensalidade

**Como** usuário autenticado (administrador ou aluno),  
**quero** visualizar a lista de planos de mensalidade ativos,  
**para** consultar os valores, tipos e condições disponíveis no clube de corrida.

**Critérios de aceitação:**
- O sistema exibe apenas os planos que estão com status ativo
- A listagem pode ser consultada por qualquer usuário autenticado
- Cada item apresenta as informações principais do plano (nome/tipo, descrição, valor e duração)
- Caso não existam planos ativos cadastrados, o sistema exibe uma mensagem informativa

---

### HU006: Editar plano de mensalidade

**Como** administrador do clube de corrida,  
**quero** editar os dados de um plano existente,  
**para** atualizar nome, preço, duração ou descrição sem comprometer o histórico dos registros anteriores.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode editar planos
- Ao salvar a edição, o sistema desativa a versão anterior do plano e cria um novo registro ativo com os dados atualizados
- Caso o ID do plano informado não exista, o sistema retorna erro informando que o plano não foi encontrado
- Após a atualização, apenas a nova versão do plano aparece na listagem de planos ativos

---

### HU007: Desativar plano de mensalidade

**Como** administrador do clube de corrida,  
**quero** desativar um plano de mensalidade que não será mais ofertado,  
**para** removê-lo das opções disponíveis sem apagar seu registro histórico do banco de dados.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode desativar planos
- Ao confirmar a desativação, o sistema realiza uma exclusão lógica, alterando o status do plano para inativo sem excluí-lo fisicamente do banco
- Caso o ID do plano informado não exista, o sistema retorna erro informando que o plano não foi encontrado
- Planos desativados deixam de aparecer na listagem de planos ativos

---

### HU008: Listar alunos vinculados a um plano

**Como** administrador do clube de corrida,  
**quero** consultar a lista de alunos associados a um plano específico,  
**para** acompanhar e identificar os assinantes vinculados.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode consultar os alunos vinculados a um plano
- Caso o ID do plano informado não exista, o sistema retorna erro informando que o plano não foi encontrado
- A listagem exibe os dados dos alunos vinculados ao plano (nome, matrícula, CPF, e-mail, telefone, data de nascimento, status e turma atual ou "Sem Turma")
- Caso não existam alunos associados ao plano, o sistema retorna uma lista vazia com uma mensagem informativa

---

## Gestão de Alunos

### HU009: Listar alunos cadastrados

**Como** administrador do clube de corrida,  
**quero** visualizar a lista de alunos cadastrados no sistema,  
**para** acompanhar os atletas ativos, seus planos e suas respectivas turmas.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode acessar a listagem geral de alunos
- Cada registro exibe as informações principais do aluno (nome, matrícula, CPF, e-mail, telefone, status, plano contratado e turma vinculada ou "Sem Turma")
- Caso não existam alunos cadastrados, o sistema exibe a lista vazia com uma mensagem informativa

---

## Gestão de Turmas

### HU010: Cadastrar turma

**Como** administrador do clube de corrida,  
**quero** cadastrar uma nova turma informando nome, nível (iniciante, médio ou avançado), horário de início e horário de término,  
**para** organizar os grupos de treino.

**Critérios de aceitação:**
- O formulário exige os dados obrigatórios da turma: nome, nível da turma, horário de início e horário de término
- Toda turma cadastrada é iniciada automaticamente com status ativo e contagem inicial de zero alunos vinculados
- Após o cadastro, a turma passa a ser exibida na listagem de turmas ativas

---

### HU011: Listar turmas

**Como** usuário autenticado (administrador ou aluno),  
**quero** visualizar a lista de turmas ativas do clube de corrida,  
**para** consultar os nomes, níveis, horários e a quantidade de alunos vinculados.

**Critérios de aceitação:**
- O sistema retorna apenas as turmas que estão com status ativo
- Cada item da listagem exibe nome, nível da turma (iniciante, médio ou avançado), horário de início, horário de término e a quantidade de alunos ativos vinculados
- Caso não existam turmas ativas cadastradas, o sistema exibe uma lista vazia e uma mensagem informativa

---

### HU012: Editar turma

**Como** administrador do clube de corrida,  
**quero** editar os dados de uma turma existente,  
**para** atualizar seu nome, nível ou horários de início e término conforme a necessidade dos treinos.

**Critérios de aceitação:**
- O administrador pode alterar o nome, o nível da turma, o horário de início e o horário de término, preservando o identificador e o status ativo do registro
- Caso o ID da turma informado não exista, o sistema retorna erro informando que a turma não foi encontrada
- Após salvar, os dados atualizados e a contagem atual de alunos vinculados são refletidos imediatamente na listagem de turmas ativas

---

### HU013: Desativar turma

**Como** administrador do clube de corrida,  
**quero** desativar uma turma que não está mais em funcionamento,  
**para** removê-la da listagem ativa sem apagar seu registro histórico do banco de dados.

**Critérios de aceitação:**
- O sistema impede a desativação caso a turma ainda possua alunos ativos vinculados, retornando erro e orientando a remoção ou realocação dos alunos antes
- Caso não haja alunos vinculados, o sistema realiza uma exclusão lógica, alterando o status da turma para inativo sem excluí-la fisicamente do banco
- Caso o ID da turma informado não exista, o sistema retorna erro informando que a turma não foi encontrada
- Turmas desativadas deixam de ser exibidas na listagem de turmas

---

# Histórias complementares

Estas histórias fecham as áreas previstas no [documento de visão](visao.md) que ainda não haviam sido detalhadas: vínculo aluno/turma, eventos, pagamentos, notificações e desativação de alunos. Elas estão incluídas no [story map](story-map.md) e no [backlog](backlog/README.md).

## Gestão de Alunos (complemento)

### HU014: Vincular aluno a turma

**Como** administrador do clube de corrida,  
**quero** vincular um aluno a uma turma,  
**para** organizar os treinos de acordo com o nível de experiência do atleta.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode vincular alunos a turmas
- O sistema valida se o aluno e a turma informados existem e estão ativos
- Cada aluno possui no máximo um vínculo ativo; trocar de turma desativa o vínculo anterior e cria o novo
- A contagem de alunos vinculados da turma é recalculada imediatamente após a operação
- A tentativa de vincular a uma turma desativa retorna erro informando o motivo

---

### HU021: Desativar aluno

**Como** administrador do clube de corrida,  
**quero** desativar o cadastro de um aluno que não faz mais parte do clube,  
**para** removê-lo das listagens ativas sem apagar seu histórico de pagamentos e inscrições.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode desativar alunos
- O sistema realiza exclusão lógica, alterando o status do aluno para inativo sem excluí-lo fisicamente
- Alunos inativos não conseguem realizar login (HU002)
- Alunos inativos deixam de aparecer nas listagens de alunos ativos e na contagem da turma vinculada
- Caso o ID informado não exista, o sistema retorna erro informando que o aluno não foi encontrado

---

## Gestão de Eventos

### HU015: Cadastrar evento ou corrida

**Como** administrador do clube de corrida,  
**quero** cadastrar eventos e corridas com data, local, valor e número de vagas,  
**para** abrir inscrições do clube de forma organizada.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode cadastrar eventos
- O formulário exige nome, descrição, data e hora, local, valor de inscrição e quantidade de vagas
- A data informada deve ser futura, o valor maior ou igual a zero e a quantidade de vagas maior que zero
- Todo evento cadastrado inicia com status ativo e zero inscrições
- Após o cadastro, o evento passa a aparecer na listagem de eventos

---

### HU016: Listar eventos e corridas

**Como** usuário autenticado (administrador, personal trainer ou aluno),  
**quero** visualizar os próximos eventos e corridas do clube,  
**para** consultar datas, locais, valores e vagas disponíveis.

**Critérios de aceitação:**
- O sistema exibe os eventos ativos, ordenados por data
- Cada item apresenta nome, descrição, data, local, valor de inscrição e vagas restantes
- Administradores visualizam também eventos inativos e eventos com inscrições encerradas
- Caso não existam eventos ativos, o sistema exibe uma mensagem informativa

---

### HU017: Inscrever-se em evento ou corrida

**Como** aluno do clube de corrida,  
**quero** me inscrever em um evento informando meus dados,  
**para** garantir minha vaga na corrida sem depender de mensagens privadas.

**Critérios de aceitação:**
- Apenas usuários com perfil de aluno podem se inscrever
- O sistema impede a inscrição em evento inativo ou sem vagas disponíveis, informando o motivo
- O sistema impede inscrição duplicada do mesmo aluno no mesmo evento
- O aluno deve possuir plano ativo para se inscrever
- A inscrição é criada com status **pendente** até o registro do pagamento (HU018)
- Ao final, o sistema exibe confirmação com os dados do evento e a situação do pagamento

---

## Gestão de Pagamentos

### HU018: Registrar pagamento

**Como** administrador do clube de corrida,  
**quero** registrar o pagamento de uma mensalidade ou de uma inscrição em evento,  
**para** atualizar o status financeiro sem depender de comprovantes enviados no WhatsApp.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode registrar pagamentos
- O formulário exige aluno, tipo (mensalidade ou inscrição), valor, data e forma de pagamento
- O valor informado deve ser maior que zero
- O sistema cria um registro de pagamento com status **pago** e nunca altera registros já existentes
- Quando o pagamento se refere a uma inscrição, o status da inscrição muda para **confirmada**
- O sistema gera uma notificação de confirmação para o aluno (HU020)

---

### HU019: Consultar histórico de pagamentos

**Como** aluno do clube de corrida,  
**quero** consultar meu histórico de pagamentos,  
**para** saber se minha mensalidade e minhas inscrições estão em dia.

**Critérios de aceitação:**
- Alunos visualizam apenas seus próprios pagamentos; administradores visualizam todos
- Cada registro apresenta data, tipo, descrição, valor e status
- O histórico é ordenado por data, do mais recente para o mais antigo
- Caso não existam pagamentos, o sistema exibe uma mensagem informativa

---

## Comunicação

### HU020: Visualizar notificações

**Como** usuário autenticado do QJRun,  
**quero** visualizar notificações automáticas sobre treinos, vencimentos e eventos,  
**para** não perder informações importantes no meio das mensagens do WhatsApp.

**Critérios de aceitação:**
- O sistema gera notificações automaticamente nos eventos: vínculo do aluno a uma turma, vencimento de plano, abertura de evento e confirmação de pagamento
- A listagem apresenta mensagem, data e indicador de não lida, ordenada da mais recente para a mais antiga
- O usuário pode marcar uma notificação como lida
- O contador de não lidas é atualizado após a leitura
- Caso não existam notificações, o sistema exibe uma mensagem informativa

