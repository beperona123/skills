# skills

Skills de agente que eu uso em vários projetos, independentes de stack. Funcionam no **Claude Code**, **Codex** e **Antigravity** (formato `SKILL.md`).

| Skill | Para que serve |
| --- | --- |
| [`code-comments`](skills/code-comments/SKILL.md) | Audita e padroniza comentários de código em PT-BR: remove ruído, mantém o "porquê" e alinha com o código atual. |
| [`project-docs`](skills/project-docs/SKILL.md) | Cria e mantém documentação viva (Markdown enxuto, Swagger/OpenAPI, mapa de docs no `AGENTS.md`) e detecta drift entre docs e código. |
| [`portfolio-readme-builder`](skills/portfolio-readme-builder/SKILL.md) | Monta o README de portfólio (banner, badges, galeria, diagramas, PT/EN) a partir da codebase e verifica links, imagens e caminhos pessoais. |
| [`workflow-gate`](skills/workflow-gate/SKILL.md) | Cria, audita ou adapta o workflow de engenharia de um projeto (AGENTS.md, PR gate, code review, governança de skills) e executa o fluxo até o PR. |

Todas são de invocação manual (`disable-model-invocation: true`): o agente só as usa quando você chama pelo nome (ex.: `/project-docs`).

Skills específicas de um projeto (como o fluxo de PR de cada repositório) ficam no próprio projeto, em `.agents/skills/`, com nome próprio. Skills de terceiros são declaradas no `skills.json` do projeto apontando para o repositório original.

## Instalação

**Em um projeto que usa `skills.json`** (como o [CodiCash](https://github.com/beperona123/CodiCash)), declare a fonte e rode o sincronizador do projeto. Ele instala as skills só dentro do projeto, sem tocar nos diretórios globais dos agentes (o script vem em `skills/workflow-gate/scripts/sync_skills.py`):

```json
{
  "name": "beperona123-skills",
  "repo": "https://github.com/beperona123/skills",
  "ref": "main",
  "skills": ["skills/code-comments", "skills/project-docs", "skills/portfolio-readme-builder", "skills/workflow-gate"],
  "invocation": "manual"
}
```

```bash
python scripts/sync_skills.py          # instala no projeto (.agents/skills e .claude/skills)
python scripts/sync_skills.py --check  # confere
```

**Manualmente:** copie a pasta da skill para o diretório de skills do seu agente (`~/.claude/skills/`, `~/.codex/skills/` ou `~/.agents/skills/`).

Os scripts em `scripts/` usam Python 3. `portfolio-readme-builder` precisa de Pillow e `ffmpeg` para gerar banner e mídia.

## Licença

[MIT](LICENSE)
