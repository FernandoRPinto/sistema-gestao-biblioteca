livros = {}
historico_emprestimos = []


def exibir_menu():
    print("\n=== Sistema de Gestão de Biblioteca ===")
    print("1. Adicionar livro")
    print("2. Listar livros")
    print("3. Remover livro")
    print("4. Atualizar quantidade de livros")
    print("5. Registrar empréstimo")
    print("6. Exibir histórico de empréstimos")
    print("7. Sair")


def ler_quantidade(mensagem, permitir_zero=True):
    try:
        quantidade = int(input(mensagem))
        if quantidade < 0 or (not permitir_zero and quantidade == 0):
            if permitir_zero:
                print("Erro: a quantidade não pode ser negativa.")
            else:
                print("Erro: informe uma quantidade maior que zero.")
            return None
        return quantidade
    except ValueError:
        print("Erro: informe um número inteiro válido.")
        return None


def adicionar_livro():
    titulo = input("Digite o título do livro: ").strip()
    if not titulo:
        print("Erro: o título não pode ficar vazio.")
        return
    if titulo in livros:
        print("Erro: já existe um livro cadastrado com esse título.")
        return

    autor = input("Digite o autor do livro: ").strip()
    if not autor:
        print("Erro: o autor não pode ficar vazio.")
        return
    quantidade = ler_quantidade("Digite a quantidade de exemplares: ")
    if quantidade is None:
        return

    livros[titulo] = {"autor": autor, "quantidade": quantidade}
    print(f"Livro '{titulo}' adicionado com sucesso!")


def listar_livros():
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for titulo in sorted(livros, key=str.casefold):
        dados = livros[titulo]
        print(f"{titulo} - {dados['autor']} - {dados['quantidade']} disponível(is)")


def remover_livro():
    titulo = input("Digite o título do livro que deseja remover: ").strip()
    if titulo in livros:
        del livros[titulo]
        print(f"Livro '{titulo}' removido com sucesso!")
    else:
        print(f"Erro: livro '{titulo}' não encontrado.")


def atualizar_quantidade():
    titulo = input("Digite o título do livro para atualização de quantidade: ").strip()
    if titulo not in livros:
        print(f"Erro: livro '{titulo}' não encontrado.")
        return

    nova_quantidade = ler_quantidade("Digite a nova quantidade: ")
    if nova_quantidade is None:
        return
    livros[titulo]["quantidade"] = nova_quantidade
    print(f"Quantidade do livro '{titulo}' atualizada para {nova_quantidade}.")


def registrar_emprestimo():
    titulo = input("Digite o título do livro para empréstimo: ").strip()
    if titulo not in livros:
        print(f"Erro: livro '{titulo}' não encontrado.")
        return

    quantidade = ler_quantidade("Digite a quantidade a emprestar: ", permitir_zero=False)
    if quantidade is None:
        return

    disponivel = livros[titulo]["quantidade"]
    if quantidade > disponivel:
        print(f"Erro: há apenas {disponivel} exemplar(es) disponível(is).")
        return

    livros[titulo]["quantidade"] -= quantidade
    historico_emprestimos.append({"titulo": titulo, "quantidade": quantidade})
    print(f"Empréstimo de {quantidade} exemplar(es) de '{titulo}' registrado com sucesso!")


def exibir_historico():
    if not historico_emprestimos:
        print("Nenhum empréstimo registrado.")
        return

    print("Histórico de empréstimos:")
    for emprestimo in historico_emprestimos:
        print(f"{emprestimo['titulo']} - {emprestimo['quantidade']} exemplar(es) emprestado(s)")


def main():
    opcoes = {
        "1": adicionar_livro,
        "2": listar_livros,
        "3": remover_livro,
        "4": atualizar_quantidade,
        "5": registrar_emprestimo,
        "6": exibir_historico,
    }

    while True:
        exibir_menu()
        escolha = input("Digite a opção desejada: ").strip()
        if escolha == "7":
            print("Saindo do sistema. Até logo!")
            break

        acao = opcoes.get(escolha)
        if acao:
            acao()
        else:
            print("Opção inválida. Escolha uma opção de 1 a 7.")


if __name__ == "__main__":
    main()
