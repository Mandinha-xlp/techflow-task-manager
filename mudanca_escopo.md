# Mudança de Escopo

Durante o desenvolvimento do projeto, o cliente solicitou a inclusão do campo **prioridade** nas tarefas (Baixa, Média, Alta).
Justificativa: Permitir que a equipe identifique e trate com prioridade as tarefas críticas para a operação da startup de logística.

A mudança implicou:
- Atualização do modelo `Tarefa` para incluir o atributo `prioridade`.
- Adição de testes unitários cobrindo esse novo atributo.
- Criação de um card no Kanban para implementação dessa feature.
