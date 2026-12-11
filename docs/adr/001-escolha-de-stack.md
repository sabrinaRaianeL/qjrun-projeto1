# ADR 001: Stack tecnológica da plataforma QJRun

- **Status:** Aceito
- **Data:** 05/10/2026
- **Decisores:** Danilo Tenório, Sabrina Raiane

---

## Contexto

A implementação do QJRun na disciplina de DAC (2026.1) foi separada em dois repositórios: um para a API e outro para a interface. Antes dessa divisão, era preciso definir quais tecnologias cada lado usaria para que as histórias de usuário do Projeto I fossem implementadas de forma coerente.

As decisões tiveram como entradas as entrevistas e a visão do produto — administrador e personal trainer precisam de uma rotina rápida, o aluno acessa pelo navegador do celular e há três perfis com permissões diferentes — além do que o grupo já vinha usando nas disciplinas de back-end e front-end:

- API REST com regras de negócio concentradas no servidor;
- Autenticação com token e senha criptografada (HU001–HU003);
- Persistência relacional para alunos, planos, turmas, eventos, inscrições e pagamentos;
- Interface responsiva, navegável e com feedback visual para ações do usuário.

---

## Decisão

A stack adotada, conferida nos arquivos de configuração dos repositórios, é:

| Camada | Tecnologia adotada | Onde está configurada |
|--------|--------------------|------------------------|
| Interface | React 19.2 + Vite 8 | `qjrun-frontend/package.json` |
| Estilização | Tailwind CSS 4 (plugin para Vite) | `qjrun-frontend/package.json` |
| Navegação e chamadas HTTP | React Router 7 + Axios | `qjrun-frontend/package.json` |
| Feedback e ícones | react-toastify, lucide-react, react-icons | `qjrun-frontend/package.json` |
| API | Spring Boot 3.2.5 + Java 21 + Maven | `pom.xml` (com wrapper `mvnw`) |
| Segurança | Spring Security + JWT (jjwt 0.11.5) | `pom.xml` e `application.properties` |
| Persistência | PostgreSQL + Spring Data JPA/Hibernate | `pom.xml` e `application.properties` (ver [ADR 002](002-banco-de-dados.md)) |
| Apoio | Bean Validation, Lombok | `pom.xml` |

As notificações automáticas descritas no README da API (envio via WhatsApp) são tratadas como integração externa, não como uma biblioteca fixada nesta decisão.

---

## Alternativas consideradas

### Interface: React + Vite vs. Angular

- **React 19 com Vite 8** foi mantido porque o grupo já trabalha com a biblioteca e porque o servidor de desenvolvimento do Vite (porta 5173) agiliza o ajuste das telas. O ecossistema escolhido — Router, Axios, Tailwind e ícones — cobre navegação, requisições, layout e feedback sem ferramentas adicionais.
- **Angular** foi descartado pela estrutura mais pesada e pela curva de aprendizado, desnecessárias para o conjunto de telas do clube.
- **Next.js** foi considerado, mas a aplicação já consome uma API REST separada, então renderização no servidor não traria benefício para este escopo.

### Estilização: Tailwind CSS vs. Bootstrap vs. CSS puro

- **Tailwind CSS 4** foi escolhido para montar layouts responsivos diretamente nos componentes, atendendo o requisito de uso no celular sem folhas de estilo paralelas.
- **Bootstrap** foi deixado de lado porque deixaria as telas com aparência genérica e exigiria sobrescrever classes.
- **CSS puro** daria controle total, mas aumentaria o trabalho repetitivo para dois desenvolvedores.

### API: Spring Boot vs. Node.js com Express

- **Spring Boot 3.2.5** foi escolhido porque o time tem prática com Java e porque Spring Security, JWT e JPA já entregam autenticação e persistência com pouca configuração.
- **Node.js com Express** exigiria implementar de novo autorização e acesso a dados, sem vantagem para as regras do clube.

### Autenticação: JWT stateless vs. sessão no servidor

- **JWT com jjwt 0.11.5** atende à HU002: o token carrega o perfil do usuário e a API valida cada requisição, sem guardar estado de sessão.
- **Sessão com cookie** foi descartada porque acoplaria frontend e backend e complicaria o consumo da API por outros clientes.

### Build da API: Maven vs. Gradle

- **Maven** prevaleceu porque o repositório já traz o wrapper `mvnw`, o que padroniza a versão e dispensa instalação global.
- **Gradle** não traria ganho perceptível ao projeto e exigiria reaprender o build.

---

## Consequências

**Positivas:**
- As duas aplicações evoluem em repositórios separados, com histórico e versões independentes.
- As versões ficam registradas em `pom.xml` e `package.json`, reduzindo diferenças entre as máquinas do grupo.
- Spring Security + JWT permitem autorizar por `PerfilAcesso` no servidor, sem depender de esconder botões na interface.
- Tailwind facilita a responsividade pedida nas entrevistas com o aluno corredor.

**Negativas / Riscos:**
- API e frontend rodam em origens diferentes, o que exige configuração de CORS no Spring Boot.
- `application.properties` versiona o segredo JWT e a senha do banco; esses valores precisam sair do repositório e virar variáveis de ambiente.
- A integração de pagamentos e a notificação via WhatsApp ainda não têm uma biblioteca definida, o que pode mudar a stack quando forem implementadas.
- Não há containerização nem hospedagem decidida até o momento; publicar a API será tratado à parte.

---

## Revisão

Revisar quando a publicação da aplicação for definida ou quando entrarem integrações de pagamento e mensageria. Trocar linguagem ou framework só se houver impedimento técnico; ajustes de versão e configuração não mudam esta decisão.
