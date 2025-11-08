# TechFlow Task Manager

**Autor:** Amanda de Melo Alencar

Projeto de exemplo que implementa um gerenciador de tarefas simples (CRUD) em Python (console),
desenvolvido com práticas ágeis (Kanban) e integração contínua via GitHub Actions.

## Objetivo
Implementar um sistema básico de gerenciamento de tarefas para simular um fluxo de trabalho ágil,
permitindo criar, listar, editar e excluir tarefas, além de atribuir prioridade.

## Estrutura do repositório
- `src/` - código fonte
- `tests/` - testes automatizados (Pytest)
- `docs/` - documentação e diagramas
- `.github/workflows/` - configuração do CI (GitHub Actions)

## Como executar (local)
1. Criar e ativar um ambiente virtual (opcional):
```bash
python -m venv venv
source venv/bin/activate  # macOS / Linux
venv\Scripts\activate   # Windows (PowerShell)
```
2. Instalar dependências (apenas pytest se desejar rodar testes):
```bash
pip install pytest
```
3. Executar a aplicação console:
```bash
python src/app.py
```
4. Rodar testes:
```bash
pytest
```

## Mudança de escopo
Durante o desenvolvimento, foi adicionada a funcionalidade de **prioridade** para as tarefas (baixa, média, alta),
a pedido do cliente fictício (startup de logística). A justificativa e detalhes estão no arquivo `docs/mudanca_escopo.md`.

## Observações
Este repositório é um projeto didático para a disciplina de Engenharia de Software.
