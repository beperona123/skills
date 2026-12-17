<!-- GUIDE: apague todos os comentários "GUIDE" antes de entregar. Troque cada {{PLACEHOLDER}} por texto real e confira cada fato. Estrutura e regras: references/skeleton.md e references/identity.md. -->
<div align="center">

![{{NOME}}]({{MIDIA}}/banner.jpg)

**{{TAGLINE}}**

**Português** | [English](README.en.md)

<!-- GUIDE: tecnologias e plataformas = destaque 1 (engine com logo); meta = destaque 2 (sem logo). Sem badge de ferramenta de apoio nem de contagem de conteúdo. Cores de references/identity.md / palette.json. -->
![{{ENGINE}}](https://img.shields.io/badge/{{ENGINE}}-{{VERSAO_OU_TEXTO}}-{{ACENTO_1}}?style=flat-square&logo={{SLUG_ICONE}}&logoColor={{ACENTO_1}}&labelColor={{FUNDO}})
![{{LINGUAGEM}}](https://img.shields.io/badge/{{LINGUAGEM}}-linguagem-{{ACENTO_1}}?style=flat-square&labelColor={{FUNDO}})
![{{PLATAFORMA_1}}](https://img.shields.io/badge/plataforma-{{PLATAFORMA_1}}-{{ACENTO_1}}?style=flat-square&labelColor={{FUNDO}})
![G%C3%AAnero](https://img.shields.io/badge/g%C3%AAnero-{{GENERO}}-{{ACENTO_2}}?style=flat-square&labelColor={{FUNDO}})
![Jogadores](https://img.shields.io/badge/jogadores-{{JOGADORES}}-{{ACENTO_2}}?style=flat-square&labelColor={{FUNDO}})

[**{{ACAO_PRINCIPAL}}**]({{LINK_PRINCIPAL}}) · [Arquitetura](#arquitetura) · [Decisões técnicas](#decisões-técnicas) · [Documentação](#documentação)

</div>

## Índice

- [Sobre o jogo](#sobre-o-jogo)
- [Galeria](#galeria)
- [Principais sistemas](#principais-sistemas)
- [Como jogar](#como-jogar)
- [Arquitetura](#arquitetura)
- [Decisões técnicas](#decisões-técnicas)
- [Explorar o código](#explorar-o-código)
- [Documentação](#documentação)

## Sobre o jogo

**{{NOME}}** é {{O_QUE_E: gênero, jogadores, engine e linguagem, onde está publicado (código ou link)}}. {{PREMISSA}}

{{ORIGEM_E_CONTEXTO: estúdio, parceiros com link, curso, prazo; papel do autor, na voz do autor}}

## Galeria

<!-- GUIDE: só imagens, sem legenda. Confira que nenhum quadro mostra texto de HUD desatualizado. -->
<div align="center">

<img src="{{MIDIA}}/{{GIF}}" width="100%" alt="{{ALT_GIF}}">

<img src="{{MIDIA}}/01-{{NOME_1}}.jpg" width="49%" alt="{{ALT_1}}"> <img src="{{MIDIA}}/02-{{NOME_2}}.jpg" width="49%" alt="{{ALT_2}}">
<img src="{{MIDIA}}/03-{{NOME_3}}.jpg" width="49%" alt="{{ALT_3}}"> <img src="{{MIDIA}}/04-{{NOME_4}}.jpg" width="49%" alt="{{ALT_4}}">

</div>

## Principais sistemas

<!-- GUIDE: 6 a 9 itens, uma frase cada, termo-chave em negrito, sem nomes de arquivo/classe/ID e sem contagens. Itens do mesmo tipo entram numa categoria com sublista. -->
- **{{SISTEMA}}:** {{UMA_FRASE}}
- **{{CATEGORIA}}:** {{UMA_FRASE}}
  - {{ITEM_1}}
  - {{ITEM_2}}

## Como jogar

{{ONDE_JOGAR, PLATAFORMAS E CONTROLES HABITUAIS (sem listar teclas se for multiplataforma)}}

{{AÇÕES POSSÍVEIS EM UMA FRASE}}

## Arquitetura

{{UMA_FRASE_SOBRE_COMO_A_ENGINE_ESTRUTURA_O_PROJETO}}

### Game loop

<!-- GUIDE: um parágrafo com o ciclo que o jogador repete (ex.: contexto -> missão -> objetivo -> puzzle -> inimigos -> concluir), em ordem, sem nomes de código. Depois o SVG animado gerado por scripts/make_loop_svg.py (PT/EN, escuro/claro). Se houver falha/derrota, explique com precisão o que volta ao estado anterior e o que não volta. -->
{{PARAGRAFO_DO_CICLO}}

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/gameloop-pt-dark.svg">
  <img src="docs/media/gameloop-pt-light.svg" alt="{{DESCRICAO_DO_CICLO}}" width="100%">
</picture>

</div>

{{O_QUE_ACONTECE_QUANDO_O_JOGADOR_FALHA}}

### Como os sistemas conversam

<!-- GUIDE: 3 origens apontando para um núcleo de 3 a 5 sistemas; rótulos curtos, sem nomes de código. -->
```mermaid
flowchart TB
    {{ORIGEM_A}}["{{ROTULO}}"]
    subgraph NUCLEO["{{NUCLEO}}"]
        direction LR
        {{NO_1}}["{{ROTULO}}"]
    end
    {{ORIGEM_A}} -->|"{{ACAO}}"| {{NO_1}}
```

## Decisões técnicas

<!-- GUIDE: 5 a 7 tópicos, uma frase cada, ideia em negrito, português simples. -->
- **{{DECISAO}}:** {{UMA_FRASE}}

## Explorar o código

{{DIZER_QUE_O_REPOSITORIO_É_PARA_LER_O_CODIGO_E_QUE_NAO_ABRE_NO_EDITOR_SE_FALTAREM_ASSETS; PORTA_DE_ENTRADA_DA_DOCUMENTACAO; COMO_VER_O_JOGO_FUNCIONANDO}}

## Documentação

{{1_A_2_FRASES_SOBRE_COMO_A_DOCUMENTACAO_FOI_FEITA (IA/MCP, scripts de apoio) E ONDE FICA}}

| Documento | Descrição |
| --- | --- |
| [{{ARQUIVO}}]({{CAMINHO}}) | {{DESCRICAO_EM_LINGUAGEM_SIMPLES}} |

{{O_QUE_O_TESTE_AUTOMATIZADO_GARANTE_CONFORME_O_CODIGO}}

---

<div align="center">

{{MENSAGEM_FINAL_CURTA}}

*{{LINHA_DE_NAO_AFILIACAO_SE_HOUVER_MARCA_DE_TERCEIROS}}*

</div>

<!-- TODO({{AUTOR}}): adicionar a seção "Licença" quando o arquivo LICENSE for definido. -->
