# Diátaxis, Progressive Disclosure no AGENTS.md e Padrões de Swagger/OpenAPI

---

## 1. Framework Diátaxis (redação técnica)

### Princípios-guia

1. **Clareza:** escreva em linguagem simples, direta e sem ambiguidade. Defina termos específicos do domínio no primeiro uso.
2. **Precisão:** garanta que nomes de classes, rotas, caminhos, comandos e trechos de código batam exatamente com a codebase atual.
3. **Orientação ao leitor:** cada documento precisa ajudar um leitor concreto (mantenedor, novo dev ou agente de IA) a entender ou executar algo real.
4. **Consistência:** mantenha tom, terminologia e estrutura consistentes em todo o projeto (sempre em PT-BR).
5. **Voz ativa e divulgação progressiva (*progressive disclosure*):** comece pela visão geral (simples) e desça para detalhes específicos apenas onde importa. Prefira tabelas e diagramas Mermaid a paredes de texto.

### Os quatro quadrantes (não misturar propósitos)

- **Tutoriais** *(orientado a aprendizado):* passos práticos guiando um iniciante até um resultado funcional.
- **Guias práticos / How-to** *(orientado a objetivo):* receita curta e recorrente para uma tarefa do dia a dia (ex.: rodar localmente, adicionar nova fase ou endpoint). **Não** mantenha em `docs/` tutoriais pontuais de clique em painel externo para setup/primeiro deploy já executado — absorva os fatos duráveis de infraestrutura e fluxo CI/deploy em `docs/arquitetura.md` e delete o guia descartável.
- **Referência** *(orientado a informação):* descrição técnica objetiva da maquinaria — contratos, rotas (Swagger/OpenAPI), tabelas de entidades, variáveis de ambiente, flags de CLI.
- **Explicação** *(orientado a entendimento):* arquitetura, fronteiras entre módulos, fluxo de dados, game loop, invariantes e decisões técnicas (ADRs).

Na maioria dos projetos enxutos, `README.md` cobre visão geral + setup rápido (How-to), `docs/arquitetura.md` cobre Explicação, `docs/sistemas.md` / `docs/entidades.md` / `docs/dados.md` combinam Explicação + Referência enxuta por domínio, e **Swagger/OpenAPI** cobre a Referência de rotas em backends.

---

## 2. Progressive Disclosure no `AGENTS.md` / `CLAUDE.md`

- **Arquivo raiz enxuto:** mantenha o `AGENTS.md` raiz focado no que vale para 100% das tarefas (descrição em 1 frase, comandos não-óbvios, regras universais e links para arquivos temáticos).
- **Sem duplicar padrões óbvios:** não escreva instruções vagas ou redundantes como *"escreva código limpo"*, *"siga boas práticas"* ou *"use TypeScript"* num repo que já é TypeScript.
- **Sem contradições:** se encontrar instruções conflitantes no `AGENTS.md` ao plugar o bloco de documentação, sinalize a contradição ao usuário antes de decidir qual prevalece.
- **Links verificados:** todo documento citado na tabela `Área do código → Documentação` precisa existir no repositório e ter o caminho relativo validado.
- **Árvore rasa:** prefira links diretos em 1 nível (`docs/arquitetura.md`, `docs/sistemas.md`) em vez de hierarquias profundas de subpastas.

---

## 3. Referência de Swagger / OpenAPI por stack (Backends)

Ao detectar uma API HTTP/REST sem Swagger/OpenAPI (ou com cobertura incompleta), use a integração idiomática da stack já presente no projeto:

| Stack / Framework | Lib idiomática de Swagger/OpenAPI | Ponto típico de registro | O que documentar em cada rota |
|---|---|---|---|
| **Fastify (Node/TS)** | `@fastify/swagger` + `@fastify/swagger-ui` (e `fastify-type-provider-zod` se usar Zod) | Plugin registrado em `app.ts` / `config/swagger.ts` antes das rotas | `schema` (`tags`, `summary`, `params`, `querystring`, `body`, `response` por status, `security`) |
| **Express (Node/TS/JS)** | `swagger-jsdoc` + `swagger-ui-express` (ou `tsoa` / `zod-to-openapi` se o repo já usar) | Middleware `/docs` em `app.ts` + JSDoc `@openapi` ou registro central de schemas | Paths, parâmetros, body, respostas por status, bearer/cookie auth, tags |
| **NestJS (Node/TS)** | `@nestjs/swagger` | `SwaggerModule.setup('docs', app, document)` em `main.ts` | `@ApiTags`, `@ApiOperation`, `@ApiResponse`, `@ApiBearerAuth`, `@ApiProperty` nos DTOs |
| **FastAPI (Python)** | Nativo (`/docs`, `/redoc`, `/openapi.json`) | Instância `FastAPI(title=..., version=...)` | `tags`, `summary`, `response_model`, `responses`, `Field(description=...)` nos modelos Pydantic |
| **ASP.NET Core (C#)** | `Microsoft.AspNetCore.OpenApi` / `Swashbuckle.AspNetCore` | `Program.cs` (`AddEndpointsApiExplorer`, `AddSwaggerGen`, `UseSwaggerUI`) | `.WithTags`, `.WithSummary`, `.Produces<T>`, XML comments se habilitado |
| **Spring Boot (Java/Kotlin)** | `springdoc-openapi-starter-webmvc-ui` | Auto-configurado em `/swagger-ui.html` | `@Tag`, `@Operation`, `@ApiResponses`, `@Schema` nos DTOs |
| **Go (Gin / Echo / Chi)** | `swaggo/swag` + middleware (`gin-swagger` / `echo-swagger`) ou `oapi-codegen` | Comentários `@Summary`/`@Router` + geração `swag init` | Tags, params, request/response structs, status codes, `@Security` |
| **Outra stack / sem lib adequada** | Arquivo `docs/openapi.yaml` (OpenAPI 3.1) | Referenciado em `docs/arquitetura.md` e no mapa do `AGENTS.md` | Todos os endpoints, schemas, códigos de status e autenticação |

### Checklist mínimo de cobertura Swagger/OpenAPI

- Todas as rotas HTTP ativas do código aparecem agrupadas por **tags de domínio** (ex.: `Auth`, `Vendas`, `Despesas`).
- Cada rota declara método, path real, resumo direto em PT-BR, parâmetros/body esperados, respostas de sucesso e erro principais (ex.: `200/201`, `400`, `401/403`, `404`).
- Esquema de autenticação real (`Bearer JWT`, `Cookie`, `API Key`) configurado globalmente e marcado apenas nas rotas protegidas.
- Endpoint de UI (ex.: `/docs`) respeita configuração de ambiente do projeto (não expor segredos nem alterar comportamento de produção sem alinhar com o usuário).
