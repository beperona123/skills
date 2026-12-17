# skills

Skills de agente reutilizáveis em qualquer projeto, compatíveis com **Claude Code**, **Codex** e **Antigravity** (padrão [`SKILL.md`](https://agentskills.io)).

## Como funcionam as skills

Uma **skill** é um pacote de instruções em Markdown (`SKILL.md`, com scripts e referências opcionais) que ensina o agente a executar uma tarefa recorrente seguindo um padrão definido — revisão de comentários, documentação viva, README de portfólio ou workflow de engenharia até o PR.

Todas as skills deste repositório usam invocação manual (`disable-model-invocation: true`): o agente não dispara sozinho em qualquer conversa; você chama explicitamente pelo comando (ex.: `/workflow-gate`, `/code-comments`, `/project-docs`, `/portfolio-readme-builder`).

| Skill | Para que serve |
| --- | --- |
| [`code-comments`](skills/code-comments/SKILL.md) | Audita e padroniza comentários em PT-BR: remove ruído, mantém só o "porquê" e alinha com o código atual. |
| [`project-docs`](skills/project-docs/SKILL.md) | Cria e mantém documentação viva (Markdown enxuto, Swagger/OpenAPI em APIs e mapa de docs no `AGENTS.md`). |
| [`portfolio-readme-builder`](skills/portfolio-readme-builder/SKILL.md) | Monta README de portfólio (banner, badges, galeria, diagramas Mermaid, PT/EN) e audita links e vazamentos. |
| [`workflow-gate`](skills/workflow-gate/SKILL.md) | Padroniza o workflow multi-agente do projeto (`AGENTS.md`, `CONTRIBUTING.md`, TDD, code review independente, PR gate e sync de skills). |

## Instalação

### 1. Via CLI (`npx skills` — padrão rápido)

Este repositório segue a estrutura compatível com a CLI [`skills`](https://skills.sh) (mesmo padrão usado por repositórios como `mattpocock/skills` e `pbakaus/impeccable`):

```bash
# Listar as skills disponíveis
npx skills add beperona123/skills --list

# Instalar todas no agente atual
npx skills add beperona123/skills

# Instalar uma skill específica (ex.: workflow-gate)
npx skills add beperona123/skills --skill workflow-gate
```

### 2. Em projetos multi-agente (`skills.json` + `sync_skills.py`)

Para que qualquer contribuidor ou agente (Claude Code, Codex ou Antigravity) tenha exatamente as mesmas skills **no nível do projeto** sem alterar os diretórios globais da máquina:

1. Copie [`skills/workflow-gate/scripts/sync_skills.py`](skills/workflow-gate/scripts/sync_skills.py) para `scripts/sync_skills.py` do projeto (ou rode `/workflow-gate` em modo setup).
2. Declare as fontes no `skills.json` na raiz do projeto:

```json
{
  "sources": [
    {
      "name": "beperona123-skills",
      "repo": "https://github.com/beperona123/skills",
      "ref": "main",
      "skills": [
        "skills/code-comments",
        "skills/project-docs",
        "skills/portfolio-readme-builder",
        "skills/workflow-gate"
      ],
      "invocation": "manual"
    }
  ]
}
```

3. Sincronize e valide antes de trabalhar:

```bash
python scripts/sync_skills.py          # baixa as externas para .agents/skills/ e espelha em .claude/skills/
python scripts/sync_skills.py --check  # valida sem rede (usado no gate do projeto)
```

## Como as skills são organizadas nos projetos

| Tipo | Onde fica | Como entra no projeto |
| --- | --- | --- |
| **Gerais do autor** | Neste repositório (`beperona123/skills`) | Declaradas em `sources` do `skills.json` ou via `npx skills add` |
| **Específicas do projeto** | `.agents/skills/<nome>/SKILL.md` no próprio repo (ex.: `pr-workflow`, `pr-code-review`) | Versionadas no Git do projeto |
| **De terceiros** | Repositório original (ex.: `mattpocock/skills`, `pbakaus/impeccable`) | Declaradas em `sources` do `skills.json` apontando para o upstream |

> **Regra de ouro:** o sincronizador escreve apenas dentro do projeto (`.agents/skills/` para Codex/Antigravity e `.claude/skills/` para Claude Code, ambos ignorados para skills externas) e nunca altera `~/.claude`, `~/.codex`, `~/.gemini` ou `~/.agents`.

## Pré-requisitos opcionais

- **Python 3** para executar `scripts/sync_skills.py`.
- **Pillow** e **ffmpeg** (opcionais) apenas se usar os scripts de geração de banner/mídia do `portfolio-readme-builder`.

## Licença

[MIT](LICENSE)
