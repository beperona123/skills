---
name: portfolio-readme-builder
description: >
  Cria ou refaz o README de GitHub de um projeto (jogo, app, biblioteca) no padrão de portfólio do
  usuário: banner 1200×340, badges shields.io na paleta da arte (tecnologias e plataformas), galeria só com
  imagens (GIF + 4 capturas), sistemas em linguagem simples, diagrama Mermaid, decisões técnicas e
  documentação, em português e inglês. A skill varre a codebase,
  entende o contexto, faz perguntas ao usuário, extrai frames/GIF de um trailer, monta o banner e
  verifica o resultado (links, imagens, mojibake, caminhos pessoais). Use SEMPRE que o usuário pedir
  para criar, padronizar, melhorar ou traduzir um README de GitHub/portfólio, "README no estilo do The
  Last Hope", banner, badges, screenshots ou GIFs de README. Keywords: README, GitHub, portfólio,
  portfolio readme, banner, badges, shields, screenshots, GIF, trailer, Mermaid, README.en.md, padronizar.
---

# portfolio-readme-builder

Gera o README de portfólio do usuário com **a mesma composição em todos os projetos e a identidade de cada um** (cores e banner saem da arte do projeto). Referências de qualidade: o README do The Last Hope (`beperona123/The-Last-Hope`) e o do Nictheroy By Night (`beperona123/NictheroyByNight`); leia um deles, no repositório do usuário, antes de escrever.

Arquivos da skill (caminhos relativos a esta pasta):
- `references/skeleton.md`: seção por seção, o que escrever, o que evitar e de onde tirar os fatos.
- `references/identity.md`: banner, badges, paleta, mídia e idiomas.
- `references/interview.md`: as perguntas ao usuário.
- `templates/README.pt.md`, `templates/README.en.md`: esqueleto com `{{PLACEHOLDERS}}`.
- `scripts/discover.py`, `extract_media.py`, `make_banner.py`, `verify_readme.py`: Python 3 (Pillow para os dois do meio; `ffmpeg` para a mídia).

## Regras que não mudam

1. **Fato conferido ou fora.** Todo número, nome de arquivo, classe, tecla e comportamento citado foi medido ou lido no código/documentação/página oficial. Se não deu para confirmar, corte ou pergunte. Contagens vêm de `git ls-files`, `wc` ou do `discover.py`, e saem com "cerca de" quando arredondadas.
2. **Pergunte antes de afirmar sobre pessoas e organizações.** Créditos, estúdios, parceiros, marcas de terceiros e papéis vêm do usuário. Não liste nomes que ele não pediu. Frases sobre organizações são mostradas ao usuário antes de irem para o PR.
3. **Nada pessoal na mídia nem no texto.** Corte overlays do cliente (nome de jogador, ID de sessão), caminhos locais, e-mails, segredos. Olhe cada quadro ampliado.
4. **Arquivos de motor não sobem.** `.uasset`, `.psd`, `.blend` e afins ficam fora do Git: exporte PNG/SVG para a pasta de mídia.
5. **Não torne nada público e não mergeie sozinho.** O README pode ir para branch e PR; visibilidade do repositório e merge são do usuário.
6. **Português com acentos, UTF-8.** Escreva arquivos com a ferramenta de edição (não por pipe de console, que troca acentos por `?`). O verificador pega `??`.
7. **Sem emojis, sem marketing.** Voz do autor, frases diretas.
8. **Escreva para quem nunca viu o código.** Nada de nomes de arquivo, classe, device, ID de missão, contagens internas (missões, linhas, arquivos, atores, GB) nem termos em inglês sem necessidade. Sistemas e decisões técnicas: **uma frase por tópico**, ideia em negrito, hierarquia (categoria > itens) quando vários itens são do mesmo tipo.
9. **Galeria só com imagens**, sem legendas nem descrição. Troque quadros que mostrem texto de HUD desatualizado.
10. **Sem seção "Equipe e créditos"** (o README é do autor, e a atuação dele já está em "Sobre"), a menos que o usuário peça. Sem badge de ferramenta de apoio; use badges de plataforma.
11. **Documentação linkada precisa bater com o código.** Confira antes de linkar; corrija o documento ou não o linke. Descreva o teste automatizado **como ele realmente funciona** (ex.: teleporta e conclui, não "joga").

## Fluxo

### 1. Contexto
- Leia `AGENTS.md`/`CLAUDE.md` do projeto (regras de branch, PR, arquivos proibidos) e a memória do projeto, se existir.
- Rode `python scripts/discover.py <repo>` e leia a saída: engine, linguagens, maiores arquivos, docs, binários fora do Git, ferramentas.
- Leia o código dos maiores arquivos e o índice da documentação (`docs/`, `Architecture/`, `Documentations/`). Procure a **página oficial** do projeto (loja, itch.io, Steam, Fortnite, site) e leia a descrição e o trailer. Páginas que bloqueiam `WebFetch` (403) costumam abrir num navegador automatizado.
- Se já houver README, leia e preserve o que for verdade.

### 2. Perguntas
Siga `references/interview.md` com `AskUserQuestion`: identidade, idiomas, fonte da mídia, banner, origem do projeto, créditos, marcas e permissões, licença.

### 3. Mídia
- **Vídeo/trailer:** baixe para **fora do repositório** (a pasta de rascunho da sessão). Streams HLS o ffmpeg lê direto (`ffmpeg -i <url>.m3u8 -c copy video.mp4`).
- `python scripts/extract_media.py sheet --video video.mp4 --out sheets/ --step 2 [--crop-top N]` gera as contact sheets com tempo. **Olhe todas.** Descarte aberturas, logos, textos sobrepostos, quadros de transição e cenas escuras demais.
- Ache o overlay do cliente: amplie e clareie o canto superior esquerdo de um quadro; meça a faixa de texto e use `--crop-top` com margem.
- Escolha 4 momentos diferentes para as capturas e 1 trecho de 5 s para o GIF, fora dos tempos das capturas. Prefira cenas de ambiente e atmosfera. **Descarte quadros com texto de HUD que o jogo mudou depois do trailer** (nome de item, atalho) e confirme com o usuário o que mudou.
- `python scripts/extract_media.py extract --video video.mp4 --out <mídia> --still 01-x.jpg@36.5 ... --gif gameplay.gif@63.3+5 --crop-top N`. Confira tamanhos (capturas ≤ ~250 KB, GIF ≤ ~2,5 MB) e **abra os arquivos finais**.
- Sem trailer: peça capturas ao usuário ou use a suíte de testes do projeto, se houver e ele autorizar. Não invente imagens.

### 4. Banner e paleta
- Arte (key art) e logotipo: use o vetor, se existir, recolorido para o padrão oficial; renderize em PNG transparente (resvg, Inkscape ou similar). Se o logotipo só existir em formato de motor, peça a exportação ou recorte da própria arte.
- `python scripts/make_banner.py --art <arte> --logo <logo.png> --out <mídia>/banner.jpg --crop-top N --focus-y N --palette-out <mídia>/_build/palette.json [--erase x0,y0,x1,y1]`
- Gere 2 enquadramentos, olhe os dois e escolha. Amplie as bordas: sobra de logotipo antigo é o defeito mais comum.
- A paleta impressa (`background`, `accent_1`, `accent_2`) alimenta os badges.
- Copie os scripts usados (ou chame-os pelo caminho da skill) para `<mídia>/_build/` e escreva um README curto dizendo como regenerar. Nenhum caminho pessoal dentro deles.

### 5. Texto
- Parta de `templates/README.pt.md` e `README.en.md`. Preencha seção por seção com `references/skeleton.md`.
- Game loop: o SVG animado (CSS + SMIL, sem scripts, o GitHub anima dentro de `<img>`) sai de `scripts/make_loop_svg.py`. Renderize num navegador automatizado servindo os arquivos por `http.server` (o protocolo `file:` costuma ser bloqueado), olhe os temas escuro e claro e confira com `setCurrentTime` que o ponto cai em cada etapa. Antes de escrever o que acontece quando o jogador falha, leia o código do checkpoint: o que é restaurado e para quais inimigos.
- Mermaid: valide o `parse` e **renderize** antes de entregar. Um navegador automatizado carregando `mermaid` por CDN resolve. Nós só com um título curto (sem listas nem nomes de código), três origens apontando para um núcleo.
- Badges: teste as URLs (200) e a cor do texto. Slug de ícone inexistente some em silêncio.
- Faça o inglês a partir do português **depois** que o português estiver verificado, com os mesmos números.

### 6. Verificação
```
python scripts/verify_readme.py README.md README.en.md --online --media-dir <mídia>
```
Zero erros. Avisos: leia um a um (403 de sites que bloqueiam scripts e o `TODO` de licença são esperados). Depois:
- Releia o README contra o código **de novo**, afirmação por afirmação (próxima seção).
- Procure `Content/_Local`, caminhos locais e nomes de terceiros: `git grep -n -i -E "<usuario>|C:\\\\Users|/home/"`.
- Confira em um diff que só entraram os arquivos previstos (nada de pasta de ferramenta do navegador ou rascunho).

### 7. Entrega
- Siga as regras do projeto (branch, PR, issue). O commit leva a atribuição que o ambiente pedir. A mídia entra antes do README quando houver dois PRs; o do README pode ficar em *draft* empilhado.
- Relate com honestidade: o que foi verificado, o que não foi (por exemplo, compilação que depende de um editor fechado), o que o usuário precisa revisar (frases sobre organizações, tom, atalhos) e que o repositório continua privado.

## Checagem de fatos

Para cada frase do README, responda "onde isso está escrito?". Fontes aceitas: o código, a documentação do próprio repositório, a página oficial, medições feitas agora. Casos que enganam:
- **"Para todos"/"sempre":** o código mostra o caso geral ou só um exemplo? (ex.: "tentativas infinitas" valia só para uma das duas perseguições.)
- **Nomes de métodos e eventos:** copie do código, não do que você lembra.
- **Números de documentos antigos:** confirme contra o código atual.
- **Papéis do usuário:** só os que ele disse. **Tom de estúdio/parceiro:** só o que ele aprovou.
- **Controles:** só os que aparecem no HUD, no código ou na documentação.

## Manutenção da skill

Ao aprender uma lição nova (um defeito recorrente de banner, um ícone de badge que não existe, um padrão de decisão técnica que o usuário elogiou), atualize `references/` e os scripts e rode `verify_readme.py` nos READMEs de referência para garantir que continuam passando.
