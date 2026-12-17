# Esqueleto do README, seção por seção

Ordem fixa (títulos em português; em inglês use os equivalentes). Cada seção diz **o que escrever**, **de onde tirar os fatos** e **o que evitar**. Os exemplos prontos estão em `templates/` e no README do Nictheroy By Night (a versão mais recente do padrão).

## 0. Cabeçalho (`<div align="center">`)
Banner, tagline em negrito (1 frase: gênero + gancho), seletor de idioma, badges, links rápidos (jogar/baixar · arquitetura · decisões técnicas · documentação). Badges: engine, linguagem, **plataformas em que o jogo/app roda**, gênero, jogadores. Não use badges de ferramentas de apoio (scripts de automação, Python/PowerShell usados só nos bastidores) nem de contagens de conteúdo ("52 missões"): são detalhes que o leitor não precisa.

## 1. Índice
Lista de âncoras das seções seguintes. Âncoras no padrão do GitHub: minúsculas, acentos mantidos, espaços viram `-`.

## 2. Sobre o jogo
2 parágrafos. 1º: o que é, gênero, número de jogadores, engine/linguagem, **onde está publicado (inclua o código ou link aqui; não crie um parágrafo "Status:")** e a premissa. 2º: **origem e contexto** (estúdio, parceiros com link, curso, prazo, papel do autor), na voz do autor, só o que o usuário confirmou. Evite adjetivos de marketing e contagens internas (missões, linhas, arquivos).

## 3. Galeria
GIF sozinho no topo e 4 capturas em 2×2, **só imagens**: sem legenda, sem cabeçalho de tabela, sem frase de origem. Use `<div align="center">` com `<img width="49%">` (ver templates). O texto alternativo é curto e serve só para acessibilidade. Antes de escolher os quadros, confira que **nenhum mostra texto desatualizado do HUD** (nome de item ou atalho que o jogo mudou depois do trailer): troque o quadro em vez de explicá-lo. Se o projeto não tem capturas, a seção some.

## 4. Principais sistemas
Lista de 6 a 9 itens, **uma frase por item**, com o termo-chave em negrito e sem rótulos longos antes dos dois pontos. Linguagem de quem nunca viu o código: **nada de nomes de arquivo, classe, device ou ID de missão**, sem contagens internas e com o mínimo de termos em inglês. Quando vários itens são do mesmo tipo (puzzles, terminais, documentos), agrupe-os sob **uma categoria** com sublista (hierarquia), em vez de um bloco único com tudo misturado. Cada item precisa ser verificável no código (a verificação é sua; o texto não cita o arquivo).

## 5. Como jogar (ou Como usar / Como rodar)
- Onde achar (código da ilha, link da loja, release) e em que plataformas roda.
- Controles: se o jogo é multiplataforma (PC, console, mobile), **não liste teclas**; diga que usa os controles habituais da plataforma/engine e descreva as ações possíveis em uma frase (andar, interagir, abrir o inventário...). Use só o vocabulário atual do jogo: confira se nomes de itens ou atalhos do trailer ainda valem.
- Jogo com build: link das *Releases* + instruções. Biblioteca/app: instalação e exemplo mínimo.

## 6. Arquitetura
Uma frase sobre como a engine estrutura o projeto (ex.: UEFN = dispositivos colocados no mapa + scripts em Verse). **Não** inclua tabela de pastas do repositório enquanto o código não estiver organizado em módulos, nem estatísticas (arquivos, linhas, classes).
A seção tem duas subseções, nesta ordem:
1. `### Game loop`: um parágrafo com o ciclo que o jogador repete (ordem real do jogo, linguagem simples) e um **SVG animado** em loop (um ponto percorre as etapas e acende a atual), com variantes PT/EN e escuro/claro via `<picture>` (`prefers-color-scheme`). Gere com `scripts/make_loop_svg.py` (edite `TEXT` e as cores). Depois do SVG, uma ou duas frases sobre o que acontece quando o jogador falha. **Seja preciso sobre o que volta ao estado anterior**: confira no código se o checkpoint restaura só a posição ou também inventário, botões e missão, e se isso vale para todos os inimigos ou só para um tipo. Não escreva "inimigos restauram itens"; o inimigo pega o time, o checkpoint restaura.
2. `### Como os sistemas conversam`: diagrama **Mermaid** simples: 3 origens apontando para um núcleo de 3 a 5 sistemas, 6 a 12 setas, rótulos de nó curtos (1 a 3 palavras, em português), rótulos de seta de 1 a 3 palavras, sem nomes de código e sem listas dentro dos nós. Valide o `parse` e **olhe a renderização**.

## 7. Decisões técnicas
Seção própria (não é subseção da arquitetura). 5 a 7 tópicos, **uma frase por tópico**, em português simples, com a ideia em negrito: decisões e aprendizados que um recrutador técnico gosta de ver (estado por jogador, configuração no editor sem código, sinais entre sistemas, recuperação de falhas, limites da plataforma que você anotou). Se uma decisão facilita o trabalho de quem não programa (ex.: criar uma missão = acrescentar um item nas listas do editor), diga isso. Sem nomes de classe, números de missão ou contagens.

## 8. Explorar o código (ou Abrir o projeto na <engine>)
Depende do que o repositório contém:
- **Projeto completo:** passos numerados (clonar, instalar a versão da engine, abrir a cena/arquivo, rodar).
- **Só o código e a documentação** (assets e binários fora do git): diga, direto, que o repositório serve para **ler e entender o código** e que **não abre no editor** por não conter mapas, modelos nem outros assets. Aponte a porta de entrada da documentação e como ver o resultado (jogar). **Não** cite tamanhos, quantidade de atores ou arquivos, o sistema de versionamento interno da engine, nem ferramentas que dependem do editor aberto.

## 9. Documentação
Se o desenvolvimento usou IA/MCP ou scripts de apoio, diga em 1 a 2 frases o que foi feito e que isso gerou a documentação. Tabela documento → descrição **em linguagem simples** (o que o leitor encontra ali, sem detalhes de implementação). Só documentos que existem. Se há teste automatizado, explique o que ele garante **conforme o código realmente faz** (ex.: "leva o jogador a cada objetivo e conclui a missão", não "interage com todos os botões" se não for verdade). Antes de linkar um documento, confira se ele bate com o código atual: corrija o documento ou não o linke.

## 10. Encerramento
Sem seção "Equipe e créditos": o README é do autor e a atuação dele já está em "Sobre". Só crie créditos se o usuário pedir, e sem nomes de terceiros não autorizados. Termine com uma mensagem curta (jogue / obrigado) e, havendo marca de terceiros, a linha de não afiliação. Deixe o comentário `TODO` de licença se ainda não há `LICENSE` (o verificador avisa).

## Regras gerais
- Texto direto, voz do autor, sem emojis e sem frases de efeito. Português correto com acentos (grave sempre em UTF-8 e confira: nenhum `??`).
- **Leitor de fora:** quem lê não viu o código. Corte jargão interno (IDs, nomes de classe, siglas), contagens que ninguém pediu e termos em inglês desnecessários.
- Todo comportamento citado foi **conferido** (ver "Checagem de fatos" no `SKILL.md`), mesmo que o texto final não traga o nome do arquivo.
- Links relativos para o que está no repositório; imagens com texto alternativo.
- Nunca publique: caminhos locais (`C:\Users\...`), nomes de máquina, IDs de sessão, e-mails, segredos, nomes de terceiros não autorizados.
