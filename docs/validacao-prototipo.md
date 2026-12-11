# Validação do Protótipo: QJRun

## Informações gerais

- **Ferramenta:** Figma (protótipo navegável)
- **Acesso ao protótipo:** [Ver no Figma →](https://www.figma.com/make/Dw0gXYuQkslcNpgKstcoBx/Prot%C3%B3tipo-QJRun?t=PGr4I9IY7u840Kzu-1)
- **Sessões realizadas:** 2 sessões individuais, com 1 participante cada (2 participantes no total)
- **Perfil dos participantes:** gestor do clube de corrida (que também atua como personal trainer) e um dos alunos participantes do clube
- **Metodologia:** teste de usabilidade com tarefas definidas + entrevista pós-teste

---

## Tarefas testadas

1. Criar uma conta no QJRun (HU001)
2. Fazer login na plataforma (HU002)
3. Consultar turmas ativas e horários de treino (HU012)
4. Inscrever-se em um evento ativo (HU021)
5. Consultar faturas e copiar o código Pix para pagamento (HU025)

---

## Resultados por tarefa

### Tarefa 1: Criar conta

| Participante | Perfil | Concluiu? | Tempo | Dificuldades |
|---|---|---|---|---|
| P1 | Gestor do clube | Sim | 1min 15s | Demorou alguns segundos para localizar o link "Cadastre-se" abaixo do botão de acesso rápido na tela inicial |
| P2 | Aluno do clube | Sim | 1min 50s | Ficou em dúvida sobre os valores de cada opção no seletor "Plano ativo" (Mensal, Trimestral, Semestral) |

**Conclusão:** Os 2 participantes concluíram o cadastro com sucesso. Como melhoria de usabilidade, identificou-se a necessidade de exibir o valor ao lado do nome de cada plano no seletor (`Mensal`, `Trimestral`, `Semestral`) e dar maior destaque visual ao link `Cadastre-se`.

---

### Tarefa 2: Login

Os 2 participantes concluíram sem dificuldades, compreendendo imediatamente a alternância entre os perfis `Administrador` e `Aluno` na tela de acesso. Tempo médio: 18 segundos.

---

### Tarefa 3: Consultar turmas e horários

| Participante | Perfil | Concluiu? | Tempo | Dificuldades |
|---|---|---|---|---|
| P1 | Gestor do clube | Sim | 25s | Nenhuma, acessou diretamente o menu "Turmas" na barra lateral e visualizou os cards com nível, horário e alunos vinculados |
| P2 | Aluno do clube | Sim | 48s | Procurou um item de menu dedicado às turmas na barra lateral antes de notar que o nome da turma ("Primeiros Passos") e o horário ("06:00–07:00") já estavam exibidos no card "Minha Turma" da tela inicial |

**Conclusão:** Os 2 participantes concluíram a consulta. Para o gestor, a grade em cards com ícone de relógio e badge de nível foi imediata, para o aluno, a exibição no card resumo da `Área do Aluno` funcionou bem após a leitura inicial, embora o nome e o horário da turma ficassem discretos abaixo do nível (`Iniciante`). Identificou-se a necessidade de adicionar um menu dedicado às turmas para o aluno.

---

### Tarefa 4: Inscrever-se em um evento

*Tarefa executada exclusivamente pelo participante P2 (perfil Aluno), uma vez que a inscrição em eventos é restrita aos atletas.*

| Participante | Perfil | Concluiu? | Tempo | Dificuldades |
|---|---|---|---|---|
| P2 | Aluno do clube | Sim | 42s | Ficou em dúvida inicialmente se a vaga era garantida no momento do clique ou apenas após o pagamento e a aprovação pelo gestor |

**Conclusão:** O participante concluiu a inscrição com sucesso. O modal de confirmação ajudou a esclarecer que a vaga é reservada após a aprovação e que uma cobrança automática é gerada, embora tenha surgido a necessidade de indicar também o prazo de vencimento da fatura (2 dias) antes de confirmar.

---

### Tarefa 5: Consultar faturas e copiar código Pix

*Tarefa executada exclusivamente pelo participante P2 (perfil Aluno), responsável por acompanhar suas mensalidades e taxas de inscrição.*

| Participante | Perfil | Concluiu? | Tempo | Dificuldades |
|---|---|---|---|---|
| P2 | Aluno do clube | Sim | 28s | Nenhuma, acessou o menu "Minhas Faturas", identificou a cobrança com status "Pendente" e abriu o modal "Pix Copia e Cola" imediatamente |

**Conclusão:** O participante concluiu a tarefa sem dificuldades. A separação entre cobranças de `Plano` e `Inscrição`, o destaque do selo `Pendente` e a abertura direta do modal com o código Pix tornaram o fluxo claro e rápido.

---

## Problemas identificados e ações planejadas

| # | Problema | Severidade | Ação planejada |
|---|----------|-----------|----------------|
| 1 | Link "Cadastre-se" discreto abaixo do botão de acesso rápido na tela de login | Alta | Aumentar o contraste visual e o destaque do link `Cadastre-se` na área de acesso (pendente) |
| 2 | Dúvida sobre os valores das opções no seletor "Plano ativo" do cadastro | Média | Exibir o valor mensal ao lado de cada opção (`Mensal`, `Trimestral`, `Semestral`) no formulário do aluno (pendente) |
| 3 | Ausência de uma área dedicada para consultar a turma | Média | Adicionar o item "Turmas" na barra lateral da área do aluno para listar a turma em que ele está cadastrado, horário e nível |
| 4 | Ausência do prazo de vencimento no modal de confirmação de inscrição | Baixa | Incluir observação informando o vencimento de 2 dias para pagamento da cobrança gerada (pendente) |

---

## Conclusão geral

O protótipo navegável no Figma validou os fluxos principais com o gestor e o aluno do clube, alcançando 100% de conclusão nas tarefas testadas. As melhorias levantadas durante as sessões (destaque no link de cadastro, detalhamento dos valores dos planos, inclusão de um menu dedicado às turmas na área do aluno e aviso de vencimento na inscrição de eventos) foram documentadas e priorizadas para aplicação na próxima atualização do protótipo.

Os fluxos administrativos de baixa manual de pagamentos (HU026) e aprovação de inscrições (HU019) não foram testados formalmente nesta rodada e ficam registrados para a próxima etapa de validação.
