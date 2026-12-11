# Definition of Done — QJRun

A Definition of Done (DoD) estabelece o mínimo que uma história de usuário precisa ter para ser entregue no QJRun. Como a implementação está dividida entre a API (`QJRUN_DAC_PROJECT`) e a interface (`QJRUN_DAC_PROJECT_FRONTEND`), uma história só é considerada concluída quando as verificações abaixo forem atendidas **nos repositórios em que ela mexe**.

> Todo critério de aceitação listado em [histórias.md](historias.md) precisa estar satisfeito — o checklist desta página não substitui a leitura da HU.

---

## Critérios

### Regras de negócio (API + interface)

- [ ] Cada critério de aceitação da HU foi conferido no fluxo real, com o perfil correto (Administrador ou Aluno)
- [ ] Regras do domínio foram validadas: CPF e e-mail únicos, senha com no mínimo 8 caracteres e armazenada criptografada, primeira conta criada como Administrador e demais como Aluno com matrícula e plano ativo
- [ ] Operações sensíveis respeitam o perfil: apenas o administrador cria, edita e desativa planos, turmas e eventos; o aluno consulta apenas seus próprios dados (faturas, inscrições e plano)
- [ ] Exclusão lógica foi aplicada onde a HU pede (planos, turmas e eventos): os registros antigos permanecem no PostgreSQL, mas não aparecem nas listagens ativas
- [ ] Fluxo de inscrição e pagamento foi conferido: disponibilidade de vagas, inscrição pendente, bloqueio de aluno inadimplente e baixa que aprova automaticamente a inscrição
- [ ] Cenários de erro retornam mensagem útil na tela (ID inexistente, plano inativo, vagas esgotadas, inscrição duplicada, turma com alunos ao desativar)

### API — QJRUN_DAC_PROJECT

- [ ] Endpoint e regras implementados no Spring Boot, com validação de entrada e autorização por perfil no servidor (não apenas escondendo botões na interface)
- [ ] `./mvnw test` termina sem falhas e existe ao menos um teste automatizado para a regra crítica da história (ex.: bloqueio por pagamento em atraso, aprovação de inscrição após a baixa)
- [ ] Alteração de entidade foi refletida no banco local (`jdbc:postgresql://localhost:5432/qjrun`) sem deixar coluna sem uso (ver [ADR 002](adr/002-banco-de-dados.md))
- [ ] Nenhuma credencial nova foi versionada: segredo JWT e senha do banco seguem registrados como pendência de variáveis de ambiente antes da publicação
- [ ] CORS liberado para `http://localhost:5173` quando a história consome a API pelo navegador

### Interface — QJRUN_DAC_PROJECT_FRONTEND

- [ ] Tela ou componente chama a API via Axios e trata carregamento, sucesso e erro com feedback visual (react-toastify)
- [ ] `npm run lint` e `npm run build` passam sem erros
- [ ] Fluxo testado no desktop e no navegador do celular — a persona Lucas acompanha treinos e pagamentos fora do expediente
- [ ] Rotas protegidas conferidas: sem token JWT válido há redirecionamento para o login e o logout remove o token do armazenamento local
- [ ] Sem `console.log` de depuração ou blocos de código comentados deixados no PR

### Integração e rastreabilidade

- [ ] Com API e frontend rodando juntos (Vite na porta 5173 e Spring Boot na 8080), o fluxo completo da HU funciona ponta a ponta
- [ ] O pull request foi revisado por outro integrante em cada repositório alterado
- [ ] Os PRs estão vinculados à issue da HU no board do GitHub Projects
- [ ] O card foi movido para a coluna "Done" com os critérios de aceitação confirmados

---

## O que NÃO bloqueia o "Done"

- Gateway de pagamento e envio de WhatsApp em produção: integrações externas sem biblioteca definida na [ADR 001](adr/001-escolha-de-stack.md)
- Migrações Flyway: evolução desejada na [ADR 002](adr/002-banco-de-dados.md), ainda não adotada nesta fase
- Publicação, domínio, containerização e hospedagem (decisão pendente na ADR 001)
- Cobertura de testes completa ou otimizações de performance além do necessário para um clube local

---

## Observação

A DoD vale para qualquer sprint e qualquer épico. Uma história que mexe somente na API não fica "done" apenas porque o endpoint responde: o comportamento precisa estar verificável por quem usa o QJRun. Se algum critério não pôde ser checado por dependência externa, isso é registrado no card antes de movê-lo para "Done".

> Estrutura de referência: repositório IFgram. O conteúdo acima foi escrito a partir das histórias, personas, entrevistas e ADRs do QJRun — não é uma cópia do projeto base.
