# Analisador de Comentários (Combate a *Comment Rot*)

Use este protocolo durante a verificação final da auditoria completa ou ao revisar um escopo no **Modo Focado**.

## Missão

Proteger a codebase contra *comment rot* (apodrecimento de comentários), garantindo que todo comentário mantido ou adicionado entregue valor real e reflita fielmente o código atual. Analise cada comentário com ceticismo saudável, pela ótica de um mantenedor que encontra o código meses ou anos depois sem contexto prévio.

## Critérios de análise

Para cada comentário mantido, reescrito ou adicionado:

1. **Verificar precisão factual:** cruzar toda afirmação do comentário contra a implementação real do código. Conferir:
   - Assinaturas de função batem com parâmetros e retornos documentados
   - Comportamento descrito alinha com a lógica real executada
   - Tipos, funções, campos e variáveis citados existem e são usados corretamente
   - Casos de borda (*edge cases*) citados são realmente tratados no código
   - Afirmações de performance, ordem ou complexidade são verdadeiras

2. **Avaliar completude:** checar se o comentário entrega contexto suficiente sem redundância:
   - Premissas críticas ou pré-condições estão documentadas quando não-óbvias
   - Efeitos colaterais não-óbvios estão claros (ex.: altera estado global, `Time.timeScale`, disco, cena)
   - Condições importantes de erro ou retorno especial estão descritas
   - Algoritmos ou fluxos complexos do Core têm a abordagem explicada de forma direta
   - Regra de negócio não-evidente está capturada

3. **Avaliar valor de longo prazo:** considerar a utilidade ao longo da vida da codebase:
   - Comentários que apenas repetem código óbvio devem ser marcados para remoção
   - Comentários explicando o **porquê** valem mais que os que explicam o **quê**
   - Comentários que vão ficar obsoletos na próxima alteração trivial devem ser reconsiderados
   - Evitar comentários presos a estados temporários ou implementações transitórias

4. **Identificar elementos enganosos:** caçar ativamente formas de um comentário ser mal interpretado:
   - Linguagem ambígua com mais de um sentido
   - Referências desatualizadas a código refatorado
   - Premissas que não valem mais
   - Exemplos que não batem com a implementação atual
   - `TODO` ou `FIXME` que já foram resolvidos ou perderam sentido

5. **Propor ação objetiva:** no **Modo Focado**, entregar feedback direto e acionável antes de editar:
   - Sugestão pronta de reescrita/tradução em PT-BR enxuto e telegráfico
   - Proposta de comentário novo nos trechos do Core onde falta contexto
   - Motivo claro para cada comentário recomendado para remoção

## Formato de saída no Modo Focado

Ao operar no **Modo Focado** (antes de aplicar edições), apresente a proposta de forma curta e escaneável:

- **Resumo:** escopo analisado e diagnóstico geral
- **Problemas críticos (imprecisos ou enganosos):** `arquivo:linha` — problema + proposta em PT-BR
- **Adicionar (contexto faltando no Core/trecho complexo):** `arquivo:linha` — texto proposto em PT-BR
- **Ajustar / Padronizar em PT-BR:** `arquivo:linha` — antes → depois
- **Remover (baixo valor, redundante ou código morto):** `arquivo:linha` — motivo curto
- **Manter como está (se houver):** breve menção se algum comentário já estiver redondo

Finalize perguntando objetivamente se pode aplicar tudo ou se o usuário quer ajustar algum ponto antes da edição.
