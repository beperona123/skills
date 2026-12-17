---
name: workflow-gate
description: Padroniza, audita e executa o workflow de engenharia, governança de skills e PR gate em PT-BR (modos setup, melhorar, adaptar e executar fluxo/PR).
disable-model-invocation: true
---

# Workflow Gate (Multi-Agente, Polivalente, PT-BR)

Padroniza o ciclo de engenharia, testes, revisão por subagente, governança de skills e entrega de PR em qualquer projeto de software — funcionando de forma idêntica no **Claude Code**, **Antigravity** e **Codex** via uma única fonte de verdade (`AGENTS.md`).

> **Princípio:** padrão de mercado enxuto e verificável, sem papelada de processo no Git, sem burocracia excessiva e sem abstrações especulativas.

Referências e utilitários incluídos nesta skill:
- Anti-overengineering e protocolo de Code Review independente: [references/anti-overengineering-e-review.md](references/anti-overengineering-e-review.md)
- Verificação antes de concluir, checklist de concorrência/idempotência, `gh --attach` e template de PR em PT-BR: [references/verificacao-e-pr.md](references/verificacao-e-pr.md)
- Sincronizador Python portável de skills (copiável para o projeto alvo): [scripts/sync_skills.py](scripts/sync_skills.py)

---

## 1. Escolha do Modo

Identifique qual modo o usuário pediu (se ambíguo, inspecione o repo e confirme em 1 linha):

| Modo | Quando usar | O que faz |
|---|---|---|
| **1. Setup (do zero)** | Repo sem workflow gate definido | Pesquisa boas práticas da stack, cria `AGENTS.md` + `CLAUDE.md`, `CONTRIBUTING.md`, scripts `check`/`gate`, `.agents/skills/pr-code-review/SKILL.md`, `skills.json` + `scripts/sync_skills.py`, `.github/pull_request_template.md` e bateria mínima de testes onde faltar |
| **2. Melhorar** | Repo já tem parte do workflow, mas com lacunas | Audita o que existe e fecha lacunas (TDD/edge cases, subagente de code review, `sync_skills.py`, `CONTRIBUTING.md`, PR em PT-BR com tabela, `gh --attach` no lugar de imagens no Git) |
| **3. Adaptar** | Repo já tem workflow consolidado ou mudou de stack | Preserva scripts, hooks e convenções que funcionam e pluga apenas as adaptações pedidas sem sobrescrever o que já está maduro |
| **4. Executar Fluxo & PR** | Entrega de tarefa/feature/fix no dia a dia | Executa Intake → Anti-Overengineering + TDD + edge cases/concorrência → Code Review independente → correções → PR Gate → PR em PT-BR com evidência visual descartável |

---

## 2. Modos 1, 2 e 3 — Setup, Melhoria e Adaptação do Repositório

### Passo A — Inventário e Pesquisa de Stack

1. Leia a raiz do repo e identifique a stack real (`package.json`, `pyproject.toml`, `*.csproj` / `ProjectSettings/`, `go.mod`, `Cargo.toml`, `AGENTS.md`, `CLAUDE.md`, `.github/`, `skills.json`, `.gitignore`).
2. **Pesquise online as melhores práticas atuais** de arquitetura, testes e quality gate para aquela linguagem/framework sempre que a stack não for trivial ou houver dúvida sobre ferramentas atuais (runner de teste padrão, linter, typechecker, convenções da versão usada).
3. Consulte a tabela polivalente para calibrar o mínimo saudável (sem overengineering):

| Stack | `check` (rápido enquanto edita) | `gate` (antes do push/PR) |
|---|---|---|
| **Node / TS (back ou front)** | `typecheck` + `lint` + unit tests | `check` + `build` + testes de integração/E2E existentes |
| **Full Stack (back + front)** | `typecheck` + `lint` + unit tests (ambos) | `check` + `build` (ambos) + testes completos |
| **Python** | `ruff check` + `mypy`/`pyright` + `pytest -q` | `check` + suíte completa de testes |
| **C# / .NET / Unity** | Build/análise estática + EditMode/unit tests | Compilação limpa + EditMode/PlayMode ou `dotnet test` |
| **Go / Rust** | `go vet` / `cargo clippy` + unit tests | `check` + `go test -race ./...` / `cargo test` + build |

### Passo B — Bateria Mínima de Testes (quando o projeto ou módulo não tem testes)

- Se o projeto inteiro ou um módulo relevante (ex.: frontend de um full stack) tiver **0 testes**:
  1. Proponha e instale o runner padrão enxuto da stack (ex.: Vitest para Vite/React/TS, pytest para Python).
  2. Crie um **conjunto enxuto de testes reais** cobrindo funções puras críticas, validação/contratos e fluxos principais que já existem — **comportamento observável**, nunca snapshots inúteis nem testes acoplados a detalhes internos.
  3. Rode os testes e garanta 100% verdes antes de seguir (se alguma feature existente tiver bug conhecido fora de escopo, documente como pendência sem usar `.skip`).

### Passo C — Padronização de Skills do Projeto (Claude + Antigravity + Codex)

Para que qualquer agente novo (local ou container) saiba exatamente quais skills o projeto usa e consiga instalá-las automaticamente:

1. **Classifique cada skill que o projeto usa** (pergunte ao usuário quando a origem não for óbvia):

   | Tipo | Exemplo | Onde fica | Como entra no projeto |
   |---|---|---|---|
   | **Específica do projeto** | fluxo de PR, gate e convenções daquele repo | `.agents/skills/<nome>/SKILL.md`, versionada no Git do projeto | Já está no repo |
   | **Geral do usuário** (nova ou existente) | skills pessoais reaproveitáveis em qualquer projeto | Repositório público de skills do usuário (ex.: `beperona123/skills`); skill nova é publicada lá primeiro, nunca copiada para o projeto | Entrada em `sources` do `skills.json` |
   | **De terceiros** | skills de outros autores no GitHub | Repositório original do autor | Entrada em `sources` do `skills.json` apontando para o upstream (repo, `ref` e caminho) |

   - **Nome único:** a skill específica do projeto **nunca** usa o nome de uma skill geral ou de terceiros (ex.: `pr-workflow` para o fluxo do projeto, e não `workflow-gate`). O sincronizador recusa conflito entre uma skill versionada e uma externa.
   - **Nunca** commite cópias de skills gerais ou de terceiros nem symlinks com caminhos locais da máquina.
2. **Manifesto `skills.json` na raiz do repo:** só `sources` (`name`, `repo`, `ref`, `skills` com os caminhos dentro da fonte e, se a skill for de chamada manual, `"invocation": "manual"`).
3. **Script Python `scripts/sync_skills.py`:** copie [scripts/sync_skills.py](scripts/sync_skills.py) para o repo (se não existir ou no Modo Melhorar). A sincronização é **só no nível do projeto, nunca global**:
   - Baixa as skills externas do `skills.json` (clone raso) para `.agents/skills/<nome>/` e gera `.agents/skills/.gitignore` listando essas pastas, para que não entrem no Git.
   - Espelha todas as skills do projeto (próprias + externas) em `.claude/skills/` (ignorado pelo Git), que é onde o Claude Code lê skills de projeto. Codex e Antigravity leem `.agents/skills/` direto.
   - Não escreve em `~/.claude`, `~/.codex`, `~/.gemini` nem `~/.agents`: as skills globais do usuário ficam intactas.
   - Só sobrescreve ou remove pastas que ele mesmo criou (marcador `.synced-from.json`); skill própria do projeto, versionada ou não, nunca é tocada, e links/junções que saiam do repo são recusados.
   - `python scripts/sync_skills.py --check` confere sem rede (pastas presentes nos dois destinos, flag manual e `.gitignore` atualizado).
4. **`.gitignore` limpo:** inclua `.claude/skills/` e garanta que caches locais de agentes não entrem no Git (o `.agents/skills/.gitignore` gerado cuida das externas; as próprias continuam versionadas).
5. **Skill local de Code Review:** se o repo ainda não tiver `.agents/skills/pr-code-review/SKILL.md`, crie uma versão enxuta derivada da Parte 2 de [references/anti-overengineering-e-review.md](references/anti-overengineering-e-review.md) para que **qualquer agente** (Claude, Antigravity ou Codex) execute a mesma revisão independente sem colidir com skills globais.
6. **Regra de governança no `AGENTS.md`:**
   - Ao entrar no projeto pela primeira vez no ambiente/container, rodar `python scripts/sync_skills.py --check` e, se faltar alguma skill, rodar `python scripts/sync_skills.py`.
   - Sempre que o usuário pedir para incluir uma nova skill no fluxo do projeto, classificá-la (item 1): específica vai para `.agents/skills/<nome>/SKILL.md`; geral do usuário é publicada no repositório de skills dele e declarada em `sources`; de terceiros é declarada em `sources` com o upstream. Depois rodar `python scripts/sync_skills.py` e validar com `--check`.
7. **`CONTRIBUTING.md` e link no `README.md`:**
   - Crie (ou atualize) `CONTRIBUTING.md` explicando o fluxo de contribuição para humanos e agentes, a tabela de skills usadas no projeto (com origem: própria, `beperona123/skills` ou terceiros) e os comandos `python scripts/sync_skills.py` e `--check`.
   - Para instalação avulsa ou global fora do projeto, o ecossistema usa `npx skills add <owner>/<repo>` (CLI padrão compatível com `beperona123/skills`, `mattpocock/skills` e `pbakaus/impeccable`); dentro do projeto, `skills.json` + `sync_skills.py` garante reprodutibilidade automática validada no gate.
   - Linke o `CONTRIBUTING.md` no `AGENTS.md` e no `README.md` (se houver).

### Passo D — Contrato Único Multi-Agente (`AGENTS.md` + `CLAUDE.md` + PR Template)

1. **`AGENTS.md`** (única fonte de verdade; `CLAUDE.md` apenas delega para `AGENTS.md` — lido por Claude Code, Antigravity e Codex). Mantenha curto e objetivo contendo:
   - Contexto inicial com links diretos para a documentação do projeto (`docs/`, Swagger/OpenAPI, deploy) para o agente ler antes de planejar ou editar.
   - Intake em 3 modos (`1. Feature / Plano`, `2. Fix / Ajuste`, `3. Exploração / Dúvida`).
   - Política de **worktree e branch isolados** (`agent/<slug>`, nunca editar na `main`), permitindo mudanças sequenciais no mesmo worktree (todas passando por TDD + Code Review + PR Gate) e **stacked PRs** (PRs empilhados em branches semânticas encadeadas quando houver múltiplas entregas coerentes).
   - Regra de anti-overengineering (foco estrito na tarefa, menor mudança completa).
   - Fluxo obrigatório: TDD → edge cases/idempotência/race conditions → Code Review por subagente independente → correções + testes → PR Gate (`check`/`gate`) → PR em PT-BR com `gh --attach` descartável para UI.
   - Proibições duras (nunca push na `main`, nunca `gh pr merge`, nunca `.skip`/`.only`/enfraquecer testes, nunca commitar prints de PR ou papelada de processo como `visual-qa.md` / `code-review.md` / pastas `fix-*`).
   - Regra de governança de skills (`skills.json` + `python scripts/sync_skills.py --check`).
   - Preserve intactas seções existentes (como `Documentação Viva (PT-BR)`).
2. **`.github/pull_request_template.md`:** template em PT-BR seguindo a Seção 5 de [references/verificacao-e-pr.md](references/verificacao-e-pr.md).
3. **Validação final do setup:** rode `python scripts/sync_skills.py --check` e rode o `gate` completo do repositório antes de reportar pronto.

---

## 3. Modo 4 — Executar Fluxo de Entrega & PR

Siga rigorosamente nesta ordem:

### 1. Intake (classifique antes de tocar em qualquer arquivo)

| Modo | Exemplos | Isolamento (Worktree + Branch) | TDD | Code Review + Gate |
|---|---|---|---|---|
| **1. Feature / Plano** | Nova funcionalidade, regra de negócio, mudança estrutural | Worktree próprio + branch `agent/<slug>` | Sim (Red → Green → Refactor) | Sim |
| **2. Fix / Ajuste** | Bug fix, regressão, ajuste visual/copy | Worktree próprio + branch `agent/<slug>` | Bug: teste de regressão falhando antes. Copy/trivial: não | Sim |
| **3. Exploração / Dúvida** | Pesquisa, auditoria, pergunta | Nenhum (somente leitura) | Não | Não |

### 1b. Worktree, Branch e PRs Empilhados (Stacking)

- **Nunca edite código diretamente na `main`** nem misture alterações não relacionadas no checkout principal.
- **1 worktree isolado + 1 branch própria (`agent/<slug>`)** por frente de trabalho.
- **Mudanças sequenciais no mesmo worktree:** permitido implementar várias mudanças coerentes em sequência no mesmo worktree desde que **todas** passem por TDD, Code Review independente e PR Gate final.
- **Stacked PRs (empilhamento):** quando uma entrega crescer ou tiver partes semanticamente independentes (ex.: refatoração/base → feature → ajuste final), divida em branches encadeadas (`agent/<parte-1>` baseada em `main`, `agent/<parte-2>` baseada em `agent/<parte-1>`) e abra PRs empilhados (`PR #2 --base agent/<parte-1>`) para manter cada PR pequeno, revisável e coerente.
- **Pós-merge:** limpe worktrees já mergeadas apenas quando não houver arquivos não commitados (nunca destrua arquivos não rastreados sem confirmação).

### 2. Implementação (Anti-Overengineering + TDD + Concorrência)

1. **Anti-overengineering:** aplique a escada de 6 passos de [references/anti-overengineering-e-review.md](references/anti-overengineering-e-review.md) — nenhuma abstração, opção ou refatoração fora do escopo pedido.
2. **Ciclo TDD:**
   - Crie o teste descrevendo o comportamento observável (Red).
   - Rode e confirme que falha pelo motivo certo.
   - Implemente o código mínimo para passar (Green) e confirme o verde.
3. **Edge cases, idempotência e race conditions:** passe pelo checklist da Seção 2 de [references/verificacao-e-pr.md](references/verificacao-e-pr.md) (duplo envio, respostas fora de ordem, estado compartilhado atômico, webhooks duplicados, limites/entradas vazias) e cubra os aplicáveis com teste.
4. **Evidência visual "Antes" (se for ajuste de UI):** se a mudança altera algo visível no front-end, capture o print do estado anterior em pasta temporária fora do Git (`$env:TEMP\pr-evidence\` ou `/tmp/pr-evidence/`) antes de alterar a UI.

### 3. Code Review por Subagente Independente (ANTES do PR Gate total)

1. Dispare um **subagente com contexto limpo** instruído a ler `.agents/skills/pr-code-review/SKILL.md` (ou a Parte 2 de [references/anti-overengineering-e-review.md](references/anti-overengineering-e-review.md)) e revisar o diff completo (`git diff --merge-base <base>` + arquivos novos + commits).
   - O subagente **nunca edita código** — apenas devolve os achados classificados (`Obrigatório corrigir`, `Recomendado corrigir`, `Opcional`) com casos concretos.
   - Se o ambiente não suportar subagente, faça revisão fria lendo apenas o diff e registre explicitamente no PR que a revisão não foi independente.
2. O agente principal **aplica as correções** dos achados válidos (`Obrigatório` e `Recomendado`; rejeita falso positivo apenas com prova concreta no código) e **re-executa os testes individuais** da área alterada para confirmar que passam.

### 4. PR Gate (com política calibrada de `--rerun-failed`)

1. Rode o **PR Gate** completo do repositório (sempre após os últimos ajustes e rebase em `origin/main` se necessário).
2. **Se alguma etapa falhar:**
   - Corrija a causa raiz e **re-rode apenas o que falhou** durante o loop de correção (sem ficar repetindo o gate inteiro do zero a cada erro).
   - **Antes de abrir o PR:**
     - Se a correção tocou **apenas em teste, lint ou docs** → a re-execução verde da etapa que falhou é suficiente.
     - Se a correção tocou em **código de produção** e o gate completo leva `<= 3 min` → faça uma passada final limpa do gate completo para garantir zero regressão cruzada (se o gate for pesado `> 5 min`, rode apenas os checks/testes mapeados aos arquivos afetados).
3. **Lei de Ferro:** nunca afirme que passou sem ter rodado o comando e lido o output real (`exit 0` e contagem de testes). Proibido `.skip`, `.only`, deletar teste ou enfraquecer asserção.

### 5. Evidência Visual Descartável + Abertura do PR (Sempre em PT-BR)

1. Verifique `git status` e `git diff --cached --stat`: zero arquivos temporários, zero segredos, zero imagens de evidência no Git.
2. **Somente se houve mudança visível no front-end/UI:** capture 1–2 prints pontuais (1x, mesmo viewport/recorte) em pasta temporária fora do Git, anexe obrigatoriamente no PR com `gh pr create --body-file <arquivo> --attach '<caminho>#<alt>'` (ou `gh pr edit <N> --attach`) e **apague os arquivos temporários** logo após confirmar o upload. **Nunca substitua prints anexados por descrição em texto.**
3. Abra o PR **sempre em PT-BR** (gravando `--body-file` em **UTF-8 sem BOM**) seguindo o padrão da Seção 5 de [references/verificacao-e-pr.md](references/verificacao-e-pr.md):
   - Título com prefixo Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `test:`, `ci:`).
   - Tipo explícito no topo do corpo.
   - Resumo enxuto.
   - Tabela real com etapas, comandos executados e contagem de testes que passaram.
   - Seção de Evidência Visual inline (somente se UI).
   - Impacto e facilidade de reversão.
4. **Nunca** dê push na `main` e **nunca** faça merge automático — entregue o link do PR pronto para revisão humana.
