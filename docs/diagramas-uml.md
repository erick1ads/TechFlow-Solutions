# Diagramas UML

## Diagrama de Casos de Uso
Cole o código abaixo em um renderizador Mermaid compatível ou use-o como referência para desenhar o diagrama no documento.

```mermaid
flowchart LR
  U[Usuário da equipe] --> C((Cadastrar tarefa))
  U --> L((Listar tarefas))
  U --> E((Editar tarefa))
  U --> X((Excluir tarefa))
  U --> F((Filtrar por prioridade e status))
```

## Diagrama de Classes
```mermaid
classDiagram
  class Tarefa {
    +int id
    +string titulo
    +string descricao
    +string prioridade
    +string status
    +cadastrar()
    +listar()
    +editar()
    +excluir()
  }
  class GerenciadorTarefas {
    +cadastrarTarefa()
    +listarTarefas()
    +editarTarefa()
    +excluirTarefa()
    +filtrarTarefas()
  }
  GerenciadorTarefas --> Tarefa
```

Nota: o primeiro desenho é uma representação simplificada dos casos de uso. Para uma entrega UML formal, represente o ator fora da fronteira do sistema e os casos de uso como elipses dentro dela.
