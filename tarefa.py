"""Módulo com a classe Tarefa"""

class Tarefa:
    def __init__(self, titulo, descricao, status="A Fazer", prioridade="Média"):
        self.titulo = titulo
        self.descricao = descricao
        self.status = status
        self.prioridade = prioridade

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "descricao": self.descricao,
            "status": self.status,
            "prioridade": self.prioridade
        }

    def __str__(self):
        return f"{self.titulo} - {self.status} - Prioridade: {self.prioridade}"
