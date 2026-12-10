# ADR 0008: Documentação em Markdown dentro de /docs

- **Status:** Aceito
- **Data:** 2026-09-21
- **Decisores:** Danilo Tenório, Sabrina Raiane

## Contexto

A entrega pede que os artefatos do semestre estejam na pasta `/docs` do repositório público. O time precisa de um formato que seja lido no GitHub sem ferramentas extras, que permita versionamento e que possua diagramas e protótipos navegáveis.

## Decisão

Escrever todos os artefatos em **Markdown**, agrupados em `/docs`, com diagramas em **Mermaid** (renderizados pelo próprio GitHub) e protótipo navegável em **HTML/CSS/JS puro** dentro de `docs/prototipo/`. O README na raiz funciona como índice único de entrada.

## Consequências

### Positivas
- Qualquer avaliador abre o repositório e lê tudo sem instalar nada.
- Diffs de texto permitem revisar a evolução de cada artefato.
- Mermaid mantém diagramas versionados junto com o texto que os explica.

### Negativas
- Wireframes em HTML são mais limitados que ferramentas de design dedicadas (Figma), mas não dependem de conta externa.
- Formatação de tabelas e diagramas exige cuidado para não quebrar a renderização.
- Não há WYSIWYG: revisão visual depende do preview do GitHub.

## Alternativas consideradas

| Alternativa | Por que não foi escolhida |
|---|---|
| PDF/Word | Difícil de versionar, buscar e linkar entre artefatos |
| Google Docs | Fora do repositório, depende de compartilhamento e acesso |
| Figma para protótipo | Exige conta e link externo; protótipo HTML permanece no repositório |

## Referências

- Índice em [`../../README.md`](../../README.md)
- Protótipo em [`../prototipo/index.html`](../prototipo/index.html)
