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

### HU014: Visualizar alunos vinculados a uma turma

**Como** administrador do clube de corrida,  
**quero** visualizar a lista de alunos vinculados a uma turma específica,  
**para** acompanhar os atletas que participam daquele horário e nível de treino.

**Critérios de aceitação:**
- Em cada turma cadastrada no sistema há um botão "Visualizar alunos vinculados" que exibe a lista de todos os alunos da turma
- Caso o ID da turma informada não exista, o sistema retorna erro informando que a turma não foi encontrada
- Caso a turma ainda não possua alunos vinculados, o sistema retorna uma lista vazia com uma mensagem informativa

---

### HU015: Vincular aluno a uma turma

**Como** administrador do clube de corrida,  
**quero** vincular um aluno cadastrado a uma turma existente,  
**para** alocar o atleta no grupo de treino adequado ao seu nível e horário.

**Critérios de aceitação:**
- Ao confirmar a vinculação, o sistema associa o aluno à turma selecionada e atualiza a contagem de alunos ativos da turma
- Caso o aluno já esteja vinculado a outra turma, sua associação é substituída pela nova turma selecionada
- Caso o ID da turma ou do aluno informado não exista, o sistema retorna erro informando que o registro não foi encontrado

---

### HU016: Remover aluno de uma turma

**Como** administrador do clube de corrida,  
**quero** desvincular um aluno de uma turma específica,  
**para** manter a organização dos grupos de treino atualizada quando um atleta deixar a turma ou precisar ser realocado.

**Critérios de aceitação:**
- Ao confirmar a remoção, o sistema desvincula o aluno da turma sem excluir seu cadastro na plataforma e atualiza a contagem de alunos ativos da turma
- Caso o aluno informado não pertença à turma especificada ou não esteja vinculado a nenhuma turma, o sistema bloqueia a operação e retorna erro
- Caso o ID do aluno informado não exista, o sistema retorna erro informando que o aluno não foi encontrado

---

## Gestão de Eventos

### HU017: Cadastrar evento

**Como** administrador do clube de corrida,  
**quero** cadastrar um novo evento informando nome, descrição, local, data, horário, número de vagas e valor da inscrição,  
**para** divulgar treinos especiais e competições para os atletas do clube.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode cadastrar eventos
- O formulário exige os campos obrigatórios: nome, local, data, horário, quantidade de vagas e valor de inscrição, permitindo descrição opcional
- Todo evento cadastrado é iniciado automaticamente com status ativo
- Após o cadastro, o evento passa a ser exibido na listagem de eventos ativos

---

### HU018: Listar eventos ativos

**Como** usuário autenticado (administrador ou aluno),  
**quero** visualizar a lista de eventos ativos do clube de corrida,  
**para** consultar informações de eventos.

**Critérios de aceitação:**
- O sistema retorna apenas os eventos que estão com status ativo
- Cada evento da lista exibe nome, descrição, local, data, horário, quantidade de vagas , valor de inscrição e quantidade de alunos já inscritos
- Caso não existam eventos ativos cadastrados, o sistema exibe uma lista vazia com uma mensagem informativa

---

### HU019: Editar evento

**Como** administrador do clube de corrida,  
**quero** editar os dados de um evento existente,  
**para** atualizar nome, descrição, local, data, horário, número de vagas ou valor de inscrição conforme necessário.

**Critérios de aceitação:**
- Apenas o usuário com perfil de administrador pode cadastrar eventos
- Caso o ID do evento informado não exista, o sistema retorna erro informando que o evento não foi encontrado
- Após salvar, os dados atualizados são refletidos imediatamente na listagem de eventos ativos

---

### HU020: Inscrever-se em um evento

**Como** aluno autenticado,  
**quero** me inscrever em um evento ativo disponível no clube de corrida,  
**para** garantir minha vaga e estar apto a participar do evento.

**Critérios de aceitação:**
- Apenas alunos autenticados podem realizar inscrição em eventos
- O sistema valida a disponibilidade de vagas antes de confirmar, bloqueando a inscrição caso o número de inscritos já tenha atingido o limite de vagas do evento
- O sistema impede que o mesmo aluno realize inscrição duplicada em um evento no qual já está inscrito
- Ao confirmar a inscrição, o aluno é adicionado à lista de inscritos do evento e o saldo de vagas disponíveis é atualizado

---

### HU021: Cancelar inscrição em um evento

**Como** aluno autenticado,  
**quero** cancelar minha inscrição em um evento no qual estou inscrito,  
**para** liberar minha vaga caso eu não possa mais participar.

**Critérios de aceitação:**
- Apenas alunos autenticados podem cancelar sua própria inscrição em eventos
- Caso o aluno não esteja inscrito no evento informado, o sistema bloqueia a operação e retorna erro informando que a inscrição não foi encontrada
- Caso o ID do evento informado não exista, o sistema retorna erro informando que o evento não foi encontrado
- Ao confirmar o cancelamento, o aluno é removido da lista de inscritos do evento e uma vaga volta a ficar disponível

---

### HU022: Desativar evento

**Como** administrador do clube de corrida,  
**quero** desativar um evento cancelado ou já encerrado,  
**para** removê-lo da listagem de eventos ativos sem apagar seu histórico e os registros de inscrição do banco de dados.

**Critérios de aceitação:**
- Apenas administradores autenticados podem desativar eventos
- Ao confirmar a desativação, o sistema realiza uma exclusão lógica, alterando o status do evento para inativo sem excluí-lo fisicamente do banco
- Caso o ID do evento informado não exista, o sistema retorna erro informando que o evento não foi encontrado
- Eventos desativados deixam de ser exibidos na listagem de eventos ativos e não aceitam novas inscrições

---

## Gestão de Pagamentos

### HU023: Gerar cobrança automática de mensalidade ou inscrição

**Como** sistema do clube de corrida (integrado ao gateway de pagamento),  
**quero** gerar automaticamente uma cobrança vinculada ao aluno ativo para mensalidade de plano ou taxa de inscrição em evento,  
**para** disponibilizar a fatura com código Pix Copia e Cola e controlar os vencimentos financeiros.

**Critérios de aceitação:**
- O sistema gera a cobrança automaticamente quando há ciclo de mensalidade de plano ou solicitação de inscrição em evento pago para um aluno
- Toda cobrança é criada com status inicial pendente, valor, referência, data de vencimento e código pix gerado via gateway de pagamento
- Quando o tipo de pagamento for mensalidade, o sistema vincula a cobrança ao plano ativo do aluno
- Quando o tipo de pagamento for taxa de evento, o sistema vincula a cobrança à inscrição correspondente

---

### HU024: Listar pagamentos

**Como** administrador do clube de corrida,  
**quero** visualizar a lista dos pagamentos registrados no sistema,  
**para** acompanhar a situação financeira, priorizando cobranças em atraso e pendentes.

**Critérios de aceitação:**
- Apenas administradores autenticados podem acessar a lista de pagamentos do clube
- A consulta retorna os resultados de forma paginada, ordenando prioritariamente os pagamentos com status atrasado e pendente
- Cada pagamento exibe o aluno vinculado, tipo de pagamento (plano ou inscrição), referência, valor, data de vencimento, data de pagamento (quando houver) e status atual
- Caso não existam pagamentos registrados, o sistema retorna uma página vazia com uma mensagem informativa

---

### HU025: Consultar faturas e código pix

**Como** aluno autenticado,  
**quero** visualizar o histórico das minhas faturas e acessar o código Pix Copia e Cola das cobranças em aberto,  
**para** acompanhar minhas mensalidades e taxas de inscrição em eventos e realizar os pagamentos pendentes.

**Critérios de aceitação:**
- O aluno autenticado pode consultar exclusivamente as suas próprias faturas
- O sistema bloqueia o acesso caso um aluno tente consultar faturas vinculadas a outro ID de usuário
- Cada fatura exibe referência, tipo de pagamento, valor, data de vencimento, data de pagamento (quando paga), status e o código pix
- Caso o aluno ainda não possua faturas registradas, o sistema retorna uma lista vazia com uma mensagem informativa

---

### HU026: Confirmar pagamento e aprovar inscrição vinculada

**Como** sistema do clube de corrida (via retorno do gateway de pagamento ou baixa administrativa),  
**quero** registrar a confirmação de uma cobrança paga e aprovar automaticamente a inscrição em evento quando aplicável,  
**para** manter o status financeiro atualizado e liberar a participação do aluno sem intervenção manual extra.

**Critérios de aceitação:**
- Ao receber a confirmação de pagamento (via webhook do gateway de pagamento ou ação de baixa por administrador autenticado ), o sistema atualiza o status da cobrança para pago e registra a data de pagamento com a data atual
- Quando o pagamento confirmado for do tipo taxa de evento e possuir uma inscrição vinculada, o sistema aprova automaticamente a inscrição correspondente
- Caso o ID do pagamento informado não exista, o sistema retorna erro informando que o pagamento não foi encontrado

---

### HU027: Atualizar automaticamente pagamentos vencidos para atrasados

**Como** sistema do clube de corrida,  
**quero** verificar periodicamente as cobranças com status pendente cuja data de vencimento já passou e alterá-las para atrasadas,  
**para** manter o controle de inadimplência sempre atualizado sem depender de verificação manual.

**Critérios de aceitação:**
- O sistema executa automaticamente uma rotina agendada periódica que consulta todas as cobranças com status pendente
- Para cada cobrança pendente cuja data de vencimento seja anterior à data atual, o sistema altera o status para atrasado
- Cobranças com vencimento na data atual ou futura permanecem com status pendente
- O status de inadimplência atualizado passa a refletir imediatamente na priorização da listagem financeira do administrador e nas verificações de bloqueio por atraso do aluno

---

