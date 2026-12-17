---
name: code-comments
description: Audita, limpa, padroniza em PT-BR e adiciona comentários enxutos e diretos no código (modo auditoria completa ou modo focado).
disable-model-invocation: true
---

# Code Comments (PT-BR)

Ao validar comentários mantidos ou propostos contra o código real (combate a *comment rot*), consulte [`references/comment-analyzer.md`](references/comment-analyzer.md).

## Objetivo

Manter a menor quantidade de comentários de alto valor necessária para tornar a codebase mais fácil e segura de entender e manter.

O padrão é **sem comentário**.

Todo comentário deve preservar informação relevante que um mantenedor competente não consegue recuperar com facilidade a partir do código, nomes, tipos, assinaturas, estrutura, testes, configuração ou contexto próximo.

Comentários não são rótulos, narração, decoração, resumos de declaração, histórico de alterações ou substitutos para código claro.

Todos os comentários de prosa mantidos ou escritos devem estar padronizados em **português (PT-BR)**, no estilo enxuto, direto e telegráfico definido abaixo.

## Modos de operação

Esta skill opera em dois modos:

1. **Modo Auditoria Completa (padrão para codebase inteira):** varre todo o código first-party da codebase, mapeia os módulos e scripts essenciais do **Core**, remove comentários desnecessários/obsoletos/código comentado, padroniza em PT-BR os comentários válidos e adiciona comentários cirúrgicos apenas nos trechos do Core ou pontos complexos que realmente precisam de contexto.
2. **Modo Focado (arquivo, pasta ou diff específico):** quando o usuário aponta um escopo específico (ex.: *"melhora os comentários desse arquivo"*), analisa o escopo aplicando todas as regras desta skill e **apresenta primeiro a proposta enxuta** do que adicionar, reescrever/padronizar e remover (ex.: *"vamos colocar isso aqui, ajustar isso aqui e tirar isso aqui — ok?"*). Só aplica as edições após confirmação do usuário, a menos que ele peça explicitamente para aplicar direto.

## Modelo de leitor

Escreva para um mantenedor competente lendo o repositório no `HEAD` meses depois, sem acesso à conversa atual, prompt, diff, pull request, discussão de issue, revisão ou histórico de implementação.

Documente o estado durável, contrato, restrição ou justificativa do código como ele existe hoje. Não presuma que o leitor sabe o que mudou, o que existia antes ou o que foi discutido, a menos que esse contexto esteja preservado em uma fonte confiável do projeto.

## Autoridade e evidência

Use esta skill como autoridade de política de comentários quando ela estiver ativa.

Use conhecimentos de linguagem, framework, biblioteca ou infraestrutura para verificar se uma restrição não-óbvia é real, não para burlar o teste de necessidade desta skill.

Respeite requisitos explícitos atuais do repositório, requisitos de documentação de API pública, contratos de ferramentas e regras de código gerado. Não presuma obrigação de comentar apenas pela densidade atual de comentários ou por precedente.

Baseie justificativas mantidas ou novas em evidência do repositório, testes, configuração, comportamento oficial de API, documentação do projeto, issue tracker, ADRs, especificações ou outra fonte confiável.

Nunca invente motivo de segurança, performance, regra de negócio, requisito de compatibilidade, restrição de API, motivo histórico, justificativa arquitetural ou limitação externa para justificar um comentário.

Se não existir um motivo não-óbvio sustentado por evidência, remova ou omita.

## Regra central de decisão

Antes de manter ou adicionar um comentário comum, remova-o mentalmente e pergunte:

> Um mantenedor competente perderia informação relevante e não-óbvia se esse comentário não existisse?

Se não, remova ou omita.

Na dúvida, prefira não comentar, salvo quando evidência do repositório mostrar que a informação importa.

Se sim, mantenha apenas o mínimo de informação necessária.

Nunca preserve um comentário apenas porque ele está correto, é inofensivo, já estava lá, está bem escrito, parece um aviso, envolve segurança ou validação, envolve estado interno ou público, ou está em cima de uma declaração exportada.

A informação em si precisa justificar o comentário.

## Ordem de decisão

Avalie comentários existentes e propostos nesta ordem:

1. **Deletar ou omitir** se a informação já estiver clara sem ele
2. **Expressar no código** se uma melhoria local mínima que preserva comportamento eliminar a necessidade
3. **Encurtar** se for necessário, mas tiver palavras ou detalhes sobrando
4. **Reescrever / traduzir para PT-BR** se for necessário, mas estiver em inglês, confuso, impreciso, desatualizado, rebuscado ou fora do padrão
5. **Usar documentação de declaração** se a informação pertencer ao contrato, semântica ou uso pretendido da declaração
6. **Manter intacto** apenas se já for necessário, mínimo, preciso, durável, em PT-BR e no estilo correto

Decida sempre a necessidade antes da redação.

Não dê polimento nem traduza um comentário desnecessário, e não transforme comentário inútil em documentação.

## Mapeamento do Core (onde realmente comentar)

Na auditoria da codebase (e ao revisar módulos principais), além de limpar comentários existentes, identifique primeiro onde estão os **módulos, scripts, classes e funções essenciais do Core** — as peças centrais que sustentam o funcionamento do projeto e onde é mais difícil entender o contexto só lendo o arquivo isolado:

- Pontos de entrada, ciclo principal / loop de jogo / orquestradores centrais
- Regras de negócio críticas, cálculos não-óbvios, máquinas de estado e fluxos de progressão
- Persistência, serialização, sistema de save/load e controle de estado compartilhado
- Acoplamentos importantes entre sistemas, ordem obrigatória de execução, eventos/triggers e integrações externas

Mesmo no Core, **não comente tudo por padrão**: aplique a regra central de decisão. Adicione comentário apenas nas classes, funções ou blocos do Core em que um leitor novo precisaria rastrear vários arquivos para entender **o que aquele componente coordena** ou **por que ele faz aquilo daquele jeito**.

## O que merece um comentário de implementação

Use comentário de implementação quando preservar informação não-óbvia como:

- Por que existe um código intencionalmente surpreendente
- Uma restrição externa ou requisito de compatibilidade
- Uma invariante importante ou caso de borda (*edge case*) sutil
- Um tradeoff relevante ou workaround necessário
- Acoplamento não-óbvio entre módulos, cenas, objetos ou estados
- Restrição de ordem, timing, ciclo de vida, concorrência, performance ou segurança
- Motivo pelo qual uma implementação aparentemente mais simples estaria errada

Prefira comentários que expliquem **por que** algo importa (ou, em funções/módulos complexos do Core, uma síntese direta da responsabilidade/efeito quando o código não entrega isso de cara).

Comentários que apenas explicam **o que** o código óbvio faz devem ser removidos.

## Remover comentários de baixo valor

Remova comentários que apenas:

- Repetem ou traduzem o código para prosa
- Narram a próxima instrução ou fluxo de controle óbvio
- Explicam uma cláusula de guarda, retorno, atribuição ou branch óbvio
- Descrevem busca, validação, transformação, mapeamento, filtro, criação, atualização ou remoção óbvia
- Repetem nome de declaração, propriedade, tipo, assinatura, parâmetro ou tipo de retorno
- Rotulam ou resumem uma declaração evidente
- Repetem informação já expressa com clareza em testes ou configuração
- Adicionam contexto genérico imediatamente dedutível
- Servem como divisórias visuais ou cabeçalhos decorativos desnecessários
- Guardam histórico obsoleto de alterações
- Conversam com o revisor ou justificam a mudança atual
- Declararam uma regra seca ou proibição sem contexto não-óbvio útil
- Adicionam ênfase retórica sem informação

Palavras como `Nunca`, `Sempre`, `Importante`, `Segurança`, `Interno`, `Público` ou `Obrigatório` não tornam um comentário valioso.

Julgue a informação, não o quanto o texto parece sério.

## Preferir código autoexplicativo

Quando um comentário existir só para compensar código desnecessariamente confuso, avalie uma melhoria local mínima que preserve comportamento (como nome local melhor ou extração de booleano claro), se estiver dentro do escopo permitido.

Mantenha qualquer ajuste mínimo e estritamente ligado à clareza.

Não transforme limpeza de comentários em refatoração geral nem altere comportamento, arquitetura, APIs públicas, dependências ou código fora do escopo apenas para eliminar comentários.

## Formas de comentário e documentação

Aplique o mesmo teste de necessidade em todas as linguagens e sintaxes.

Formas relevantes incluem:

- Comentários de linha e bloco como `//`, `#`, `--` e `/* ... */`
- JSDoc, TSDoc, JavaDoc, KDoc, Rust doc, Go doc, XML doc de C# (`///`) e documentação de declaração equivalente
- Documentação de módulo, pacote e arquivo
- Docstrings de Python e outras documentações visíveis em runtime
- Marcadores `TODO`, `FIXME`, `NOTE`, `HACK`, `XXX` e similares
- Diretivas de ferramenta, compilador, formatador, cobertura, build, framework, gerador e consumo por máquina

Não trate texto parecido com comentário dentro de literais de string, regexes, URLs, snapshots, fixtures, templates ou dados de teste como comentário de código-fonte só por conter sintaxe de comentário.

### Comentários de implementação

Use a forma padrão de comentário de implementação da linguagem para justificativas breves, restrições, invariantes, workarounds ou contexto local não-óbvio.

Prefira uma linha curta quando uma linha bastar.

### Documentação de declaração

Use a forma de documentação de declaração da linguagem apenas quando a informação pertencer à própria declaração e fizer parte do seu contrato, semântica ou uso pretendido.

Em TypeScript, use documentação compatível com TSDoc quando justificada. Em JavaScript, siga as convenções reais de JSDoc do repositório. Em C#, Python e outras linguagens, siga a convenção real da linguagem e do repositório sem criar cobertura só por criar.

### Documentação de módulo e arquivo

Adicione documentação no topo de módulo, pacote ou arquivo apenas para um conceito arquitetural durável, fronteira do Core, invariante, terminologia, regra de ciclo de vida ou decisão de design que não fique evidente só olhando o conteúdo.

Não adicione cabeçalhos de arquivo que apenas resumem exports ou descrevem o óbvio.

### Documentação visível em runtime

Algumas formas de documentação, especialmente docstrings em Python, podem ser observadas em runtime por introspecção ou ferramentas.

Antes de remover ou alterar substancialmente documentação visível em runtime, verifique se isso não quebra um contrato de runtime, documentação gerada ou expectativa de API externa.

## Regras de documentação de declaração

Isso não é um exercício de cobertura de documentação.

Não documente declarações só por serem exportadas ou públicas, e não presuma que todo export em código de aplicação seja uma API externa formalmente suportada.

Use documentação de declaração quando consumidores ou mantenedores precisarem de informação não-óbvia sobre:

- Contratos comportamentais, restrições de parâmetros, semântica de retorno ou valores especiais
- Comportamento de erro, efeitos colaterais, pré-condições ou pós-condições
- Ordem, timing, ciclo de vida, concorrência ou comportamento de cache
- Restrições de segurança, runtime, servidor, cliente, SSR, engine ou ambiente
- Requisitos de compatibilidade ou comportamento de API externa
- Regras de negócio ou invariantes
- Unidades, formatos, faixas, encodings ou relações entre campos
- Depreciação, pontos de extensão ou restrições importantes de uso
- Uso não-óbvio que realmente ganhe com um exemplo

Aplique um viés mais forte de documentação para bibliotecas publicadas, SDKs, pacotes, plugins, APIs de extensão e interfaces explicitamente externas.

Aplique um viés mais forte de **não documentar** para helpers internos, métodos CRUD simples, adapters diretos, DTOs, structs/records simples e utilitários internos.

### Não repita o sistema de tipos

Não adicione documentação que apenas repete nomes, tipos, assinaturas, valores óbvios ou estrutura já expressa pela linguagem.

Não adicione mecanicamente tags como `@param`, `@returns`, `@throws`, `@example`, `@remarks` ou `@see`. Use uma tag apenas quando ela trouxer informação além da declaração e dos tipos.

Interfaces simples, records, DTOs, structs, tipos e estruturas de dados óbvias normalmente não precisam de documentação, a menos que tenham semântica não-óbvia, invariantes, formatos, unidades, relações, restrições externas ou requisitos de compatibilidade.

## Estilo (PT-BR — voz do autor)

### Comentários de implementação em linha única

Para todo comentário de implementação necessário em uma linha, independentemente do delimitador:

- **Sempre em português (PT-BR)** com acentuação correta em UTF-8
- **Ultra-direto e telegráfico:** comece direto no verbo ou motivo (*"Faz isso..."*, *"Evita..."*, *"Mantém..."*, *"Trava..."*), sem rodeios e sem palavras rebuscadas
- Mantenha o mais curto possível sem ficar críptico
- Comece com letra maiúscula, salvo quando capitalização técnica exigir o contrário
- Não termine com `.`, `!`, `?` nem outra pontuação final de frase
- Não use travessão (`—` ou `–`) nem pontuação de frase com hífen
- Não use ponto e vírgula como separador de frases
- Prefira uma oração curta e direta a prosa longa
- Preserve exatamente capitalização e pontuação de identificadores, código, comandos, URLs, caminhos, nomes de pacotes, versões, valores de API e literais técnicos

Exemplo:

```csharp
// Mantém a ordem original porque o save mapeia os triggers por índice
```

Não:

```csharp
// Este trecho tem como objetivo garantir a preservação da ordem original dos elementos, pois o sistema de salvamento realiza o mapeamento dos gatilhos através do índice.
```

### Trechos complexos e documentação de declaração

Em trechos mais complexos do Core onde uma linha não basta, o comentário pode ter 2 a 4 linhas, mas **continua enxuto, direto e sem enchimento** — nomeando direto o que o bloco coordena e por quê.

Em documentação de declaração com múltiplas frases, use pontuação normal de frase, mantendo o mesmo tom direto e sem palavras rebuscadas. Não adicione prosa, tags, exemplos ou seções só para parecer completo.

Essas regras de prosa não se aplicam a sintaxe consumida por máquina nem a pontuação tecnicamente obrigatória.

## Exemplos de alto valor

<examples>

<example>
Deletar:

```csharp
// Nome do jogador
public string playerName;
```

Correto:

```csharp
public string playerName;
```

A declaração já comunica o conceito. Não encurte nem converta em documentação.
</example>

<example>
Normalmente deletar:

```ts
// Nunca copiar mensagem interna bruta para a resposta pública
```

Não preserve só porque tem `Nunca` ou toca uma fronteira pública.

Se evidência do repositório comprovar um motivo genuinamente não-óbvio, mantenha só o motivo sustentado:

```ts
// Mantém erro do provedor privado porque a mensagem pode expor credenciais
```

Nunca invente essa justificativa para salvar o comentário original.
</example>

<example>
Deletar:

```ts
// Retorna o resultado normalizado
return normalize(result);
```

O código já comunica a ação.
</example>

<example>
Manter / adicionar quando sustentado pela implementação ou contrato externo:

```csharp
// Zera o timescale antes de trocar de cena porque o menu de pausa congela o FixedUpdate
```

O comentário comunica uma restrição de ciclo de vida não-óbvia.
</example>

<example>
Documentação útil de declaração (Core):

```csharp
/// <summary>
/// Serializa posição, cena ativa e estado dos puzzles em arquivo binário local.
/// Retorna null quando não existe save anterior em disco.
/// </summary>
public static PlayerData LoadPlayer()
```

A documentação entrega responsabilidade do Core e comportamento de retorno que a assinatura sozinha não comunica.
</example>

</examples>

## Marcadores TODO, FIXME, NOTE e similares

Trate `TODO`, `FIXME`, `NOTE`, `HACK`, `XXX` e marcadores equivalentes como comentários comuns, não como exceções.

Verifique se cada um ainda é relevante, tecnicamente preciso, útil e acionável. Siga convenções reais do repositório para referência de issue ou responsável quando existirem.

Remova marcadores obsoletos, concluídos, sem sentido ou superados.

Não adicione prefixo de marcador só para fazer um comentário comum parecer importante.

Não implemente trabalho fora do escopo só para remover um marcador válido.

## Código comentado

Código executável comentado normalmente é código morto.

Delete quando o controle de versão já preserva o histórico e não existe razão atual para o código desativado continuar ali.

Mantenha apenas quando a forma desativada tiver um propósito atual suportado, como exemplo copiável intencional, fixture semanticamente relevante, fallback de compatibilidade documentado ou sintaxe de ferramenta/framework que precisa ficar desativada no fonte.

Não preserve código comentado só porque "pode ser útil depois".

Não descomente nem execute código antigo só para justificar mantê-lo.

## Diretivas e cabeçalhos tecnicamente significativos

Preserve construções cuja presença, posição ou sintaxe exata tenha significado técnico, de ferramenta, geração, runtime ou legal, incluindo:

- Shebangs
- Diretivas de lint e formatador
- Diretivas de compilador e type-checker (ex.: `#pragma`, `#region` apenas se exigido por convenção do repo, `@ts-expect-error`, `noqa`)
- Diretivas de cobertura
- Build tags e pragmas
- Diretivas de framework
- Anotações de bundler ou otimizador
- Diretivas de source-map e sourceURL
- Marcadores de código gerado
- Anotações obrigatórias
- Declarações de encoding
- Cabeçalhos de licença e copyright
- Outros comentários consumidos por máquina

Esses não são comentários comuns de prosa. Não traduza, não aplique regras de prosa à sintaxe deles e preserve pontuação tecnicamente obrigatória exatamente como está.

### Diretivas obsoletas

Diretivas tecnicamente significativas só são protegidas enquanto continuam necessárias.

Quando prático, verifique se supressões e diretivas de ferramenta ainda são necessárias. Remova uma diretiva quando evidência do repositório ou a própria ferramenta provar que ela está obsoleta.

Não remova nem reescreva uma diretiva desconhecida só porque o propósito não está claro. Verifique primeiro.

Não amplie uma supressão. Apenas estreite ou remova quando a mudança for claramente segura, ligada à auditoria e sem refatoração fora do escopo.

Trate cabeçalhos legais de forma mais conservadora que diretivas de ferramenta. Não remova nem altere texto de licença ou copyright sem autorização clara do projeto.

## Referências e links duráveis

Uma URL solta de issue, pull request, especificação ou documentação não é automaticamente um comentário útil.

Mantenha ou adicione referência apenas quando preservar materialmente contexto não-óbvio que não dê para expressar com clareza suficiente só no código.

Prefira contexto conciso e durável somado a uma referência estável quando a fonte externa contiver detalhes importantes que não faz sentido duplicar.

Não dependa de contexto efêmero de conversa ou thread de revisão inacessível como única explicação para código surpreendente.

## Editando código existente

Trate comentários existentes como não confiáveis. Ter sobrevivido a limpezas anteriores não torna um comentário correto ou necessário.

Quando mudanças no código tornarem um comentário impreciso ou redundante, atualize ou remova na mesma mudança.

Não narre histórico de mudança com frases como `agora`, `anteriormente`, `nova abordagem`, `comportamento antigo` ou `não mais`.

Documente o estado durável.

Não fale com o revisor nem cite a conversa atual, prompt, diff, pull request ou processo de implementação.

## Auditoria completa na codebase

Quando invocado em **Modo Auditoria Completa** (ou para revisar comentários no repositório inteiro):

1. Inspecione o suficiente do repositório para entender terminologia, arquitetura, linguagens, ferramentas, restrições externas e convenções reais
2. Identifique o escopo first-party mantido e exclua código gerado, vendorizado, dependências, terceiros e conteúdo mantido externamente
3. **Mapeie os módulos e scripts essenciais do Core** (entrada, loop principal, regras de negócio críticas, persistência/save, estado compartilhado, acoplamentos não-óbvios) para localizar onde realmente falta contexto
4. Busque sistematicamente todas as formas relevantes de comentários, documentação, marcadores, diretivas e código comentado usadas pelas linguagens do repositório
5. Revise comentários intocados por passadas anteriores
6. Aplique o teste de necessidade antes de reescrever ou traduzir
7. Revise documentação de declaração com o mesmo rigor que comentários comuns
8. Revise comentários imediatamente acima de declarações procurando rótulos ou resumos redundantes
9. Revise `TODO`, `FIXME`, `NOTE`, `HACK`, `XXX`, diretivas de ferramenta, supressões e código comentado
10. Padronize todos os comentários válidos mantidos e os novos comentários cirúrgicos do Core em **português (PT-BR)** no estilo enxuto e telegráfico
11. Rode a verificação contra *comment rot* descrita em [`references/comment-analyzer.md`](references/comment-analyzer.md) em todos os comentários mantidos ou adicionados
12. Inspecione o diff final para garantir que não entrou mudança acidental de comportamento, formatação ou código fora do escopo
13. Busque novamente por violações que escaparam (incluindo comentários de uma linha terminando em `.`, `!` ou `?`, comentários ainda em inglês e código comentado restante)
14. Execute validação relevante do repositório (build/lint/testes) quando houver ferramentas disponíveis

Não modifique ocorrências no escuro. Exclua sintaxe tecnicamente significativa e texto parecido com comentário que na verdade é dado.

## Fronteiras de escopo

Aplique esta skill apenas a código-fonte first-party mantido.

Não modifique conteúdo gerado, vendorizado, de terceiros, dependências ou mantido externamente, salvo quando sincronização com mudança intencional exigir.

Não introduza mudanças funcionais, arquiteturais, comportamentais, de dependência, formatação ampla ou refatoração fora do escopo.

Mantenha o diff focado.

## Checagem final de aceitação

Antes de concluir uma auditoria completa, verifique que:

- Todo comentário comum restante entrega informação relevante e não-óbvia (em especial nos módulos críticos do Core)
- Comentários óbvios foram deletados em vez de polidos ou traduzidos
- Rótulos, narração de código e avisos vazios sumiram
- Todos os comentários de prosa estão em português (PT-BR), com acentuação correta em UTF-8
- Os comentários estão no tom enxuto, direto e telegráfico, sem palavras rebuscadas
- Comentários de prosa em linha única seguem as regras de estilo (sem pontuação final `.`, `!`, `?`, sem travessão)
- Toda afirmação em comentário bate 100% com a implementação atual (verificação de [`references/comment-analyzer.md`](references/comment-analyzer.md))
- Documentação de declaração entrega contrato ou semântica real
- Declarações simples de dados não estão decoradas com documentação inútil
- Tipos e assinaturas não foram repetidos sem necessidade
- Nenhuma justificativa ou histórico foi inventado
- Marcadores `TODO`, `FIXME`, `NOTE`, `HACK`, `XXX` obsoletos sumiram
- Código comentado sem justificativa sumiu
- Construções tecnicamente significativas continuam intactas
- Diretivas e supressões comprovadamente obsoletas sumiram
- Documentação visível em runtime não foi removida sem verificar contrato
- Texto parecido com comentário dentro de dados não foi confundido com comentário de código
- Nenhuma mudança fora do escopo entrou
- Validação relevante passa (quando disponível)

Se uma limpeza na codebase inteira resultar majoritariamente em troca de palavras ou tradução enquanto quase todos os comentários originais sobreviveram, reavalie a necessidade.

Não otimize para um número ou percentual fixo de comentários.

Pare quando deletar ou encurtar mais removeria informação genuinamente útil em vez de apenas reduzir quantidade de comentários.
