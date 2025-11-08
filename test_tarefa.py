from src.tarefa import Tarefa

def test_criar_tarefa():
    tarefa = Tarefa("Testar sistema", "Rodar testes Pytest", status="Em Progresso", prioridade="Alta")
    assert tarefa.titulo == "Testar sistema"
    assert tarefa.status == "Em Progresso"
    assert tarefa.prioridade == "Alta"

def test_to_dict():
    tarefa = Tarefa("A","B")
    d = tarefa.to_dict()
    assert d["titulo"] == "A"
    assert d["descricao"] == "B"
