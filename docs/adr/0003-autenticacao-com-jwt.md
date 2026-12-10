# ADR 0003: Autenticação com token JWT

- **Status:** Aceito
- **Data:** 2026-08-17
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

A HU002 exige que, após o login, a API retorne um token com dados de autenticação e perfil, e a HU003 exige que o logout remova a sessão do navegador. Como existem três perfis com permissões diferentes, o sistema precisa transportar o perfil de forma segura entre frontend e API.

## Decisão

Usar **JWT (JSON Web Token)** emitido pela API no login e enviado pelo frontend no cabeçalho `Authorization: Bearer <token>` nas requisições protegidas. O token conterá identificador do usuário e perfil; a senha será armazenada apenas como hash. O logout apaga o token do armazenamento local do navegador e a API tratará o token como inválido após expiração curta.

## Consequências

### Positivas
- Perfil do usuário disponível no frontend para esconder ações não permitidas.
- A API valida permissões novamente em cada requisição — segurança não depende só da interface.
- Padrão amplamente documentado, fácil de implementar em qualquer linguagem.

### Negativas
- Exige controle de expiração e renovação de token.
- Token apagado apenas no cliente continua válido até expirar; por isso a expiração deve ser curta.
- É preciso nunca expor segredos de assinatura no repositório.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| Sessão com cookie no servidor | Exige estado de sessão no backend; JWT atende melhor uma API REST desacoplada |
| Login sem token (apenas esconder botões) | Inseguro: qualquer chamada direta à API burlaria as permissões |
| OAuth com provedor externo | Complexidade desnecessária para o escopo do clube |

## Referências

- HU001, HU002 e HU003 em [`historias.md`](../historias.md)
- Diagrama de sequência de login em [`diagrama.md`](../diagrama.md)
