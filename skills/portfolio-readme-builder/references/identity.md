# Identidade visual do README (padrão do usuário)

Todos os READMEs de portfólio do usuário têm a **mesma composição** e uma **identidade própria**, que vem da arte do projeto. O modelo é o README do The Last Hope; o Nictheroy By Night é a segunda aplicação (use os dois como referência de qualidade).

| Projeto | Fundo do label | Destaque 1 (tecnologias) | Destaque 2 (meta) | De onde vieram |
| --- | --- | --- | --- | --- |
| The Last Hope | `081014` | `d6ae90` (bege do título) | `c0607a` (rosa do planeta) | Banner em pixel art |
| Nictheroy By Night | `0b0506` | `fe171d` (vermelho do logotipo) | `c6bbbf` (osso da pele do monstro) | Key art + logotipo |

A paleta nunca é escolhida "por gosto": sai do banner (`scripts/make_banner.py` imprime e salva `palette.json`). O fundo do label nunca é preto puro.

## Banner

- **1200×340**, arquivo `banner.png` (pixel art) ou `banner.jpg` (arte fotográfica, qualidade ~88, abaixo de ~100 KB), na pasta de mídia do projeto (`docs/media/` ou `Documentations/media/`, a que já existir).
- Nome do jogo/projeto **no próprio banner**, com o logotipo ou a fonte oficial. Não use texto digitado numa fonte genérica.
- Composição: a arte ocupa a largura toda e o logotipo fica de um lado (direita é o padrão), alinhado a um ponto de interesse da arte (olhos do personagem, horizonte, planeta). Nada de caixa ou moldura ao redor do logotipo.
- Se o logotipo só existe dentro de um formato do motor (`.uasset`, `.psd`, `.fig`), não suba esse arquivo: exporte um PNG/SVG e use o PNG. Se existir o vetor, prefira ele (nítido em qualquer tamanho), recolorindo para o padrão oficial.
- Se a arte já tem o logotipo embutido e ele aparece no recorte, ou corte o enquadramento para fora dele ou apague a região (`--erase`). Deixar um pedaço do logotipo original é o erro mais comum: confira as bordas ampliando.

## Badges (shields.io, `flat-square`)

Linha de 5 a 7 badges, sempre nesta ordem: tecnologias e plataformas (destaque 1; só a engine leva `logo=` e `logoColor` igual à cor), depois meta (destaque 2, sem logo).

```
![Engine](https://img.shields.io/badge/<LABEL>-<VALOR>-<COR>?style=flat-square&logo=<simple-icons-slug>&logoColor=<COR>&labelColor=<FUNDO>)
```

- Cores sem `#`. O texto da mensagem muda sozinho (escuro em fundo claro, branco em fundo escuro): confira os dois casos.
- Codifique o que for preciso na URL: espaço `%20`, `+` `%2B`, `ê` `%C3%AA`, `õ` `%C3%B5`, hífen dentro do texto `--`.
- Se o slug do ícone não existir no Simple Icons, o logo some em silêncio: compare o tamanho do SVG com e sem `logo=`. Verse (UEFN) e outras linguagens de nicho ficam sem logo.
- Badges típicos: engine (Unity, UEFN, Godot, Unreal), linguagem, **uma por plataforma em que roda** (PC, console, mobile), gênero, jogadores. **Não** use badge de ferramenta de apoio (Python/PowerShell de automação, scripts de MCP) nem de contagem de conteúdo (missões, fases): são detalhes internos.
- Rótulos no idioma do arquivo (`gênero` / `genre`, `jogadores` / `players`).

## Mídia

- **1 GIF + 4 capturas**, seção "Galeria": o GIF sozinho no topo e as capturas em 2×2 com `<img width="49%">` dentro de `<div align="center">`. **Só imagens: sem legenda, sem cabeçalho de tabela, sem linha de origem.**
- Nomes numerados e descritivos: `01-garagem-hud.jpg`, `gameplay-mac.gif`. Mídia no repositório: tudo abaixo de 5 MB; captura até ~250 KB; GIF até ~2,5 MB (560 px, 10 fps, 128 cores, ≤ 6 s).
- O texto alternativo é curto e descreve o que se vê, sem inventar significado ("Praia e barco", não "o final do jogo").
- **Sem texto de HUD desatualizado:** um nome de item ou atalho que o jogo mudou depois do trailer (ex.: "Toggle Flashlight" quando o item virou tocha) é motivo para trocar o quadro. Pergunte ao usuário se algo no HUD mudou.
- Nada de overlay do cliente (nome de jogador, ID de sessão, FPS), título do trailer, marca d'água, tela de carregamento ou debug. Corte as linhas do topo e **olhe cada quadro ampliado**.
- Sem quadro repetido entre banner, GIF e capturas.
- Guarde os scripts que geraram a mídia em `…/media/_build/` com um README curto, para quem for regenerar.

## Idiomas

Padrão: `README.md` em português e `README.en.md` em inglês, linkados na primeira linha do cabeçalho (`**Português** | [English](README.en.md)` e o inverso). Os dois têm a mesma estrutura e os mesmos números. Documentação que só existe em português é avisada no inglês ("in Portuguese").
