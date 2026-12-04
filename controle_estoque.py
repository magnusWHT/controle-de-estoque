"""
Sistema de Controle de Estoque
Atividade: Controle de Estoque de uma Loja

O programa utiliza tres listas paralelas:
- estoque: nomes dos produtos
- precos: precos correspondentes aos produtos
- quantidades: quantidades correspondentes aos produtos

As tres listas sempre mantem a mesma ordem e o mesmo tamanho.
"""


# Parte 1 - Inicializacao do sistema
estoque = ["engrenagem", "eixo", "mancal"]
precos = [50.00, 120.25, 78.50]
quantidades = [10, 5, 3]


def localizar_produto(nome):
    """Retorna o indice do produto ou -1 se ele nao existir."""
    nome = nome.strip().casefold()

    for indice, produto in enumerate(estoque):
        if produto.casefold() == nome:
            return indice

    return -1


def exibir_tabela(produtos=None):
    """Exibe os produtos em formato de tabela."""
    if produtos is None:
        produtos = [
            (nome, preco, quantidade)
            for nome, preco, quantidade
            in zip(estoque, precos, quantidades)
        ]

    print()
    print("-" * 58)
    print(f"{'Produto':<22}{'Preco (R$)':>15}{'Quantidade':>15}")
    print("-" * 58)

    if not produtos:
        print("Nenhum produto cadastrado.")
    else:
        for nome, preco, quantidade in produtos:
            print(f"{nome:<22}{preco:>15.2f}{quantidade:>15}")

    print("-" * 58)


def ler_preco():
    """Solicita um preco valido, maior ou igual a zero."""
    while True:
        try:
            preco = float(input("Digite o preco do produto (R$): ").replace(",", "."))
            if preco < 0:
                print("O preco nao pode ser negativo.")
                continue
            return preco
        except ValueError:
            print("Digite um valor numerico valido. Exemplo: 49.90")


def ler_quantidade(mensagem="Digite a quantidade em estoque: "):
    """Solicita uma quantidade inteira, maior ou igual a zero."""
    while True:
        try:
            quantidade = int(input(mensagem))
            if quantidade < 0:
                print("A quantidade nao pode ser negativa.")
                continue
            return quantidade
        except ValueError:
            print("Digite um numero inteiro valido.")


def adicionar_produto():
    """Adiciona um produto e seus dados nas tres listas."""
    nome = input("Digite o nome do novo produto: ").strip()

    if not nome:
        print("O nome do produto nao pode ficar vazio.")
        return

    if localizar_produto(nome) != -1:
        print("Esse produto ja esta cadastrado.")
        return

    preco = ler_preco()
    quantidade = ler_quantidade()

    estoque.append(nome)
    precos.append(preco)
    quantidades.append(quantidade)

    print(f'Produto "{nome}" adicionado com sucesso!')
    exibir_tabela()


def consultar_produto():
    """Consulta e apresenta os dados de um produto."""
    nome = input("Informe o produto que deseja consultar: ").strip()
    indice = localizar_produto(nome)

    if indice == -1:
        print("Produto nao encontrado.")
        return

    print("\n===== Produto encontrado =====")
    print(f"Nome: {estoque[indice]}")
    print(f"Preco: R$ {precos[indice]:.2f}")
    print(f"Quantidade: {quantidades[indice]}")
    print(f"Valor em estoque: R$ {precos[indice] * quantidades[indice]:.2f}")


def remover_produto():
    """Remove o produto e os dados correspondentes das tres listas."""
    nome = input("Informe o produto que deseja remover: ").strip()
    indice = localizar_produto(nome)

    if indice == -1:
        print("Produto nao encontrado. Nenhum item foi removido.")
        return

    produto_removido = estoque.pop(indice)
    precos.pop(indice)
    quantidades.pop(indice)

    print(f'Produto "{produto_removido}" removido com sucesso!')


def listar_produtos():
    """Lista os produtos sem ordenacao ou ordenados por nome/preco."""
    if not estoque:
        print("Nao ha produtos cadastrados.")
        return

    print("\nComo deseja listar os produtos?")
    print("[1] Listagem comum")
    print("[2] Ordem alfabetica (nome)")
    print("[3] Preco: do menor para o maior")

    opcao = input("Escolha uma opcao: ").strip()

    # A funcao zip cria tuplas para manter juntos os dados de cada produto.
    produtos = list(zip(estoque, precos, quantidades))

    if opcao == "1":
        exibir_tabela(produtos)
    elif opcao == "2":
        produtos_ordenados = sorted(produtos, key=lambda item: item[0].casefold())
        exibir_tabela(produtos_ordenados)
    elif opcao == "3":
        produtos_ordenados = sorted(produtos, key=lambda item: item[1])
        exibir_tabela(produtos_ordenados)
    else:
        print("Opcao de listagem invalida.")


def atualizar_quantidade():
    """Atualiza a quantidade de um produto ja cadastrado."""
    nome = input("Informe o produto que deseja atualizar: ").strip()
    indice = localizar_produto(nome)

    if indice == -1:
        print("Produto nao encontrado.")
        return

    nova_quantidade = ler_quantidade("Digite a nova quantidade: ")
    quantidades[indice] = nova_quantidade

    print(f'Quantidade do produto "{estoque[indice]}" atualizada!')
    print(f"Nova quantidade: {quantidades[indice]}")


def exibir_resumo():
    """Apresenta a quantidade de itens e o valor total do estoque."""
    total_unidades = sum(quantidades)
    valor_total = sum(
        preco * quantidade
        for preco, quantidade in zip(precos, quantidades)
    )

    print("\n===== Resumo do estoque =====")
    print(f"Produtos cadastrados: {len(estoque)}")
    print(f"Unidades em estoque: {total_unidades}")
    print(f"Valor total do estoque: R$ {valor_total:.2f}")


def menu_principal():
    """Executa o menu principal do sistema."""
    while True:
        print("\n========== MENU DO SISTEMA ==========")
        print("[1] Adicionar produto")
        print("[2] Consultar produto")
        print("[3] Remover produto")
        print("[4] Listar produtos")
        print("[5] Sair")
        print("[6] Atualizar quantidade")
        print("[7] Resumo do estoque")
        print("=====================================")

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            adicionar_produto()
        elif opcao == "2":
            consultar_produto()
        elif opcao == "3":
            remover_produto()
        elif opcao == "4":
            listar_produtos()
        elif opcao == "5":
            print("Saindo do sistema. Ate logo!")
            break
        elif opcao == "6":
            atualizar_quantidade()
        elif opcao == "7":
            exibir_resumo()
        else:
            print("Opcao invalida. Escolha uma opcao de 1 a 7.")


if __name__ == "__main__":
    menu_principal()
