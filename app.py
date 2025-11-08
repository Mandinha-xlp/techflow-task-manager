"""Aplicação console simples para gerenciar tarefas"""
from src.tarefa import Tarefa

def mostrar_menu():
    print("\n=== TechFlow Task Manager ===")
    print("1. Criar tarefa")
    print("2. Listar tarefas")
    print("3. Editar tarefa")
    print("4. Excluir tarefa")
    print("5. Sair")

def selecionar_tarefa(tarefas):
    if not tarefas:
        print("Nenhuma tarefa disponível.")
        return None
    for idx, t in enumerate(tarefas):
        print(f"{idx+1}. {t}")
    try:
        escolha = int(input("Selecione o número da tarefa: ")) - 1
        if 0 <= escolha < len(tarefas):
            return escolha
    except ValueError:
        pass
    print("Seleção inválida.")
    return None

def main():
    tarefas = []
    while True:
        mostrar_menu()
        opc = input("Escolha uma opção: ").strip()
        if opc == "1":
            titulo = input("Título: ")
            descricao = input("Descrição: ")
            prioridade = input("Prioridade (Baixa/Média/Alta) [Média]: ") or "Média"
            tarefas.append(Tarefa(titulo, descricao, prioridade=prioridade))
            print("Tarefa criada!")
        elif opc == "2":
            if not tarefas:
                print("Nenhuma tarefa cadastrada.")
            else:
                print("\nLista de tarefas:")
                for t in tarefas:
                    print(f"- {t}")
        elif opc == "3":
            idx = selecionar_tarefa(tarefas)
            if idx is not None:
                t = tarefas[idx]
                novo_titulo = input(f"Título [{t.titulo}]: ") or t.titulo
                nova_desc = input(f"Descrição [{t.descricao}]: ") or t.descricao
                nova_prior = input(f"Prioridade [{t.prioridade}]: ") or t.prioridade
                t.titulo = novo_titulo
                t.descricao = nova_desc
                t.prioridade = nova_prior
                print("Tarefa atualizada.")
        elif opc == "4":
            idx = selecionar_tarefa(tarefas)
            if idx is not None:
                tarefas.pop(idx)
                print("Tarefa excluída.")
        elif opc == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == '__main__':
    main()
