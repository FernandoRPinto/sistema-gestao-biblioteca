livros = {}
historico = []

def exibir_menu():
    print("=== Sistema de Gestão de Biblioteca ===")
    print("1. Adicionar livro")
    print("2. Listar livros")
    print("3. Remover livro")
    print("4. Atualizar quantidade de livros")
    print("5. Registrar empréstimos")
    print("6. Exibir histórico de empréstimos")
    print("7. Sair")

def adicionar_livro():
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    quantidade = int(input("Digite a quantidade: "))
    livros[titulo] = {"autor": autor, "quantidade": quantidade}
    print(f"Livro '{titulo}' adicionado com sucesso!")

def listar_livros():
    if not livros:
        print("Nenhum livro cadastrado.")

    else:
        for titulo, dados in sorted(livros.items()):
            print(f"Título: {titulo}, Autor: {dados['autor']}, Quantidade: {dados['quantidade']}")

def remover_livro():
    titulo = input("Digite o título do livro que deseja remover: ")
    if titulo in livros:
        del livros[titulo]
        print(f"Livro '{titulo}' removido com sucesso!")
    else:
        print(f"Livro '{titulo}' não encontrado.")

def atualizar_quantidade():
    titulo = input("Digite o título do livro para atualização de quantidade: ")
    if titulo in livros:
        nova_quantidade = int(input("Digite a nova quantidade: "))
        livros[titulo]["quantidade"] = nova_quantidade
        print(f"Quantidade do livro '{titulo}' atualizada para {nova_quantidade}.")

def registrar_emprestimo():
    titulo = input("Digite o título do livro que deseja registrar empréstimo: ")
    if titulo in livros and livros[titulo]["quantidade"] > 0:
        livros[titulo]["quantidade"] -= 1

        data = input("Digite a data do empréstimo: ")
        historico.append({"titulo": titulo, "data": data})
        print(f"Empréstimo do livro '{titulo}' registrado com sucesso!")
    else:
        print(f"Livro '{titulo}' não disponível para empréstimo.")

def exibir_historico():
    titulo = input("Digite o título do livro para visualizar o histórico de empréstimos: ")
    historico_livro = [registro for registro in historico if registro["titulo"] == titulo]
    if historico_livro:
        print(f"Histórico de empréstimos do livro '{titulo}':")
        for registro in historico_livro:
            print(f"Data do empréstimo: {registro['data']}")
    else:
        print(f"Não há histórico de empréstimos para o livro '{titulo}'.")


while True:
    exibir_menu()

    escolha = input("Digite a opção desejada: ")

    if escolha == "1":
         adicionar_livro()
    elif escolha == "2":
        listar_livros()
    elif escolha == "3":
        remover_livro()
    elif escolha == "4":
        atualizar_quantidade()
    elif escolha == "5":
       registrar_emprestimo()
    elif escolha == "6":
        exibir_historico()
    elif escolha == "7":
        print("Saindo do sistema. Até logo!")
        break

    else:
     print("Opção inválida. Por favor, escolha uma opção válida.")
