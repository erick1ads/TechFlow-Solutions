# TechFlow — Gerenciador Ágil de Tarefas

## Objetivo
Aplicação web acadêmica para apoiar uma equipe de logística no cadastro, acompanhamento e priorização de tarefas.

## Escopo inicial
- Cadastrar, consultar, editar e excluir tarefas (CRUD).
- Definir prioridade (baixa, média ou alta).
- Acompanhar status: A Fazer, Em Progresso e Concluída.
- Armazenar dados localmente com SQLite.

## Metodologia
O projeto utiliza Kanban para visualizar o fluxo de trabalho em três etapas: To Do, In Progress e Done. As tarefas são pequenas e movimentadas conforme o progresso. O quadro deve ser criado na aba Projects do GitHub.

## Tecnologias
Python, Flask, SQLite, HTML, CSS, Pytest e GitHub Actions.

## Como executar
1. Instale Python 3.10 ou superior.
2. Crie e ative um ambiente virtual:
   - Windows: `python -m venv .venv` e `.venv\Scripts\activate`
   - macOS/Linux: `python -m venv .venv` e `source .venv/bin/activate`
3. Instale as dependências: `pip install -r requirements.txt`
4. Inicie: `python app.py`
5. Abra `http://127.0.0.1:5000` no navegador.

## Como executar os testes
```bash
pip install -r requirements.txt
pytest -v
```

## Estrutura
- `app.py`: rotas e regras da aplicação.
- `models.py`: criação e acesso ao banco SQLite.
- `templates/`: páginas HTML.
- `static/`: estilos CSS.
- `tests/`: testes automatizados.
- `.github/workflows/`: pipeline de integração contínua.
- `docs/`: documentação e diagramas.

## Controle de qualidade
O GitHub Actions executa os testes Pytest em cada envio de código (push) e solicitação de integração (pull request). A automação ajuda a detectar regressões antes da integração das alterações.

## Mudança de escopo simulada
Após a primeira versão do CRUD, foi identificada a necessidade de localizar rapidamente tarefas urgentes. O escopo foi ampliado com filtros por prioridade e status na tela inicial. A mudança foi tratada como uma nova tarefa no Kanban, implementada em código e coberta por testes de regressão.

## Limitações
Esta é uma versão acadêmica demonstrativa. Não possui autenticação, hospedagem de produção, controle de permissões ou atualização em tempo real entre usuários.

## Kanban sugerido
Crie um GitHub Project com as colunas **To Do**, **In Progress** e **Done**. Cadastre os cartões listados em `docs/kanban.md` e mova-os conforme concluir cada atividade.

## Histórico de desenvolvimento
Registre as etapas reais com commits semânticos. Sugestões de mensagens estão em `docs/commits-sugeridos.md`. Não crie commits fictícios: cada mensagem deve corresponder a uma alteração efetivamente realizada.
