# ADR 0006: Perfis de acesso e primeiro administrador

- **Status:** Aceito
- **Data:** 2026-09-07
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

A visão define três perfis: Administrador, Personal Trainer e Aluno. A HU001 acrescenta uma regra de bootstrap: se não existir nenhum usuário cadastrado, a primeira conta é criada como **Administrador**; as demais como **Aluno**. Sem essa regra, não haveria como criar o primeiro administrador sem acesso direto ao banco.

## Decisão

Modelar o perfil como um campo `perfil` no usuário, com valores `ADMINISTRADOR`, `PERSONAL_TRAINER` e `ALUNO`. O cadastro público (HU001) cria `ADMINISTRADOR` apenas quando a tabela de usuários estiver vazia; senão cria `ALUNO`, exigindo data de nascimento e plano ativo, e gera matrícula única. A criação de contas `PERSONAL_TRAINER` e a promoção de alunos ficam como operação administrativa, fora do cadastro público.

## Consequências

### Positivas
- Sistema é auto-inicializável: o primeiro usuário já pode cadastrar planos e turmas.
- Evita que qualquer visitante se cadastre como administrador.
- Perfil único simplifica a autorização na API e no frontend.

### Negativas
- Regra de "primeiro usuário" precisa ser atômica para não criar dois administradores em cadastros simultâneos.
- Perfil de personal trainer depende de ação administrativa; precisa ser lembrado no planejamento.
- Se o primeiro administrador perder o acesso, só há recuperação por via administrativa direta.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| Seed com usuário administrador padrão | Exige senha padrão no repositório e cria credencial conhecida |
| Todos os cadastros como aluno e promoção manual | Bloqueia o uso inicial do sistema |
| Perfis múltiplos por usuário | Complexidade extra sem necessidade nas entrevistas |

## Referências

- HU001, HU002 e HU003 em [`historias.md`](../historias.md)
- Personas em [`personas.md`](../personas.md)
