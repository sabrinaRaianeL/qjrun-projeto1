# Definition of Ready — QJRun

A Definition of Ready (DoR) define o que uma história precisa ter antes de ser puxada para uma sprint. A ideia é evitar que o time comece a implementar no meio da dúvida e precise parar para buscar informação — sobretudo porque uma mesma HU pode exigir trabalho na API, na interface ou nos dois repositórios.

---

## Critérios

### História compreensível

- [ ] A HU está escrita em "Como [ator do clube], quero [ação], para [benefício]" e o ator é um papel real do sistema (Administrador/Personal Trainer ou Aluno)
- [ ] Os critérios de aceitação são verificáveis e estão registrados em [histórias.md](historias.md)
- [ ] O grupo concorda com o que significa "pronto" para aquela história, incluindo quais repositórios serão afetados

### Valor e prioridade

- [ ] O campo **Épico** está preenchido com um dos épicos do QJRun: Autenticação, Gestão de Planos, Gestão de Alunos, Gestão de Turmas, Gestão de Eventos ou Gestão de Pagamentos
- [ ] O campo **MoSCoW** está preenchido (Must, Should, Could ou Won't) e o motivo da prioridade está claro
- [ ] A história está ligada a uma dor real das entrevistas e personas (planilhas e WhatsApp, turmas por nível, vagas em eventos, status dos pagamentos)
- [ ] O campo **Size** está preenchido (P, M, G ou GG) e a HU cabe na sprint; se não couber, foi desdobrada em histórias menores

### Dependências e fronteiras

- [ ] As dependências com outras HUs foram identificadas e as anteriores já foram entregues ou entram antes na sprint
  - Exemplos do QJRun: cadastro (HU001) antes de login (HU002); plano ativo na escolha do aluno (HU009); turma sem alunos antes de desativar (HU014); cobrança paga antes de aprovar a inscrição (HU026)
- [ ] Está definido se o trabalho é na API, na interface ou nos dois, e quais regras de permissão (Administrador/Aluno) se aplicam
- [ ] Para histórias de pagamento ou notificação, está claro se a sprint entrega o fluxo local/simulado ou se depende de gateway e WhatsApp externos — para não travar o planejamento
- [ ] Quando a HU altera a estrutura de dados, o impacto no modelo foi ao menos sinalizado (ver [ADR 002](adr/002-banco-de-dados.md))

---

## O que NÃO precisa estar pronto

- Telas finais no Figma; um esboço de baixa fidelidade já permite estimar
- Modelo de dados e endpoints detalhados — isso é decisão de implementação, registrada em ADR somente se mudar a arquitetura
- Credenciais de produção, domínio ou ambiente de homologação
- Aprovação do professor antes de começar o trabalho
- Migrações Flyway prontas (a ADR 002 admite `ddl-auto=update` nesta etapa)

---

## Observação

DoR e DoD se complementam: a DoR diz quando a história pode entrar na sprint; a DoD diz quando pode ser entregue. Uma HU sem ator claro, sem critério verificável ou com dependência desconhecida deve voltar para o refinamento em vez de ocupar o planejamento.

> Estrutura de referência: repositório IFgram. O conteúdo acima foi escrito a partir das histórias, personas, entrevistas e ADRs do QJRun — não é uma cópia do projeto base.
