# ============================================================
# SISTEMA DE GERENCIAMENTO DE VENDAS
# Desenvolvido em Python
# ============================================================

from datetime import datetime


# ------------------------------------------------------------
# CLASSE PRODUTO
# ------------------------------------------------------------

class Produto:
    def __init__(self, codigo, nome, categoria, preco, estoque):
        self.codigo = codigo
        self.nome = nome
        self.categoria = categoria
        self.preco = preco
        self.estoque = estoque

    def exibir(self):
        print(
            f"{self.codigo:<8}"
            f"{self.nome:<20}"
            f"{self.categoria:<15}"
            f"R$ {self.preco:>8.2f}"
            f"{self.estoque:>8}"
        )

    def adicionar_estoque(self, quantidade):
        self.estoque += quantidade

    def remover_estoque(self, quantidade):
        if quantidade <= self.estoque:
            self.estoque -= quantidade
            return True

        return False


# ------------------------------------------------------------
# CLASSE VENDA
# ------------------------------------------------------------

class Venda:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []
        self.data = datetime.now()

    def adicionar_item(self, produto, quantidade):
        if produto.remover_estoque(quantidade):

            item = {
                "produto": produto,
                "quantidade": quantidade,
                "subtotal": produto.preco * quantidade
            }

            self.itens.append(item)
            return True

        return False

    def calcular_total(self):
        total = 0

        for item in self.itens:
            total += item["subtotal"]

        return total

    def exibir_nota(self):

        print("\n" + "=" * 65)
        print("                     NOTA DA VENDA")
        print("=" * 65)

        print(f"Cliente: {self.cliente}")
        print(
            f"Data: {self.data.strftime('%d/%m/%Y %H:%M')}"
        )

        print("-" * 65)

        for item in self.itens:

            produto = item["produto"]

            print(
                f"{produto.nome:<20}"
                f"{item['quantidade']:>5} x "
                f"R$ {produto.preco:>8.2f} = "
                f"R$ {item['subtotal']:>8.2f}"
            )

        print("-" * 65)

        print(
            f"TOTAL: R$ {self.calcular_total():.2f}"
        )

        print("=" * 65)


# ------------------------------------------------------------
# BANCO DE PRODUTOS
# ------------------------------------------------------------

produtos = {

    1: Produto(
        1,
        "Notebook",
        "Eletrônicos",
        3500.00,
        10
    ),

    2: Produto(
        2,
        "Mouse",
        "Periféricos",
        120.00,
        25
    ),

    3: Produto(
        3,
        "Teclado",
        "Periféricos",
        250.00,
        15
    ),

    4: Produto(
        4,
        "Monitor",
        "Eletrônicos",
        1250.00,
        8
    ),

    5: Produto(
        5,
        "Headset",
        "Áudio",
        350.00,
        12
    ),

    6: Produto(
        6,
        "Webcam",
        "Acessórios",
        280.00,
        7
    )
}


# ------------------------------------------------------------
# FUNÇÃO: LISTAR PRODUTOS
# ------------------------------------------------------------

def listar_produtos():

    print("\n" + "=" * 65)
    print("                     PRODUTOS")
    print("=" * 65)

    print(
        f"{'Código':<8}"
        f"{'Produto':<20}"
        f"{'Categoria':<15}"
        f"{'Preço':>12}"
        f"{'Estoque':>8}"
    )

    print("-" * 65)

    for produto in produtos.values():
        produto.exibir()

    print("=" * 65)


# ------------------------------------------------------------
# FUNÇÃO: CADASTRAR PRODUTO
# ------------------------------------------------------------

def cadastrar_produto():

    print("\n--- CADASTRO DE PRODUTO ---")

    try:

        codigo = int(input("Código: "))

        if codigo in produtos:
            print("Esse código já está cadastrado.")
            return

        nome = input("Nome: ")
        categoria = input("Categoria: ")
        preco = float(input("Preço: R$ "))
        estoque = int(input("Estoque inicial: "))

        novo_produto = Produto(
            codigo,
            nome,
            categoria,
            preco,
            estoque
        )

        produtos[codigo] = novo_produto

        print("\nProduto cadastrado com sucesso!")

    except ValueError:
        print("\nErro: digite valores válidos.")


# ------------------------------------------------------------
# FUNÇÃO: REPOSIÇÃO DE ESTOQUE
# ------------------------------------------------------------

def repor_estoque():

    listar_produtos()

    try:

        codigo = int(
            input("\nDigite o código do produto: ")
        )

        if codigo not in produtos:
            print("Produto não encontrado.")
            return

        quantidade = int(
            input("Quantidade para adicionar: ")
        )

        if quantidade <= 0:
            print("A quantidade deve ser maior que zero.")
            return

        produtos[codigo].adicionar_estoque(
            quantidade
        )

        print(
            f"\nEstoque atualizado!"
            f"\nNovo estoque: {produtos[codigo].estoque}"
        )

    except ValueError:
        print("Digite apenas números válidos.")


# ------------------------------------------------------------
# FUNÇÃO: REALIZAR VENDA
# ------------------------------------------------------------

def realizar_venda():

    print("\n" + "=" * 65)
    print("                     NOVA VENDA")
    print("=" * 65)

    cliente = input("Nome do cliente: ")

    venda = Venda(cliente)

    while True:

        listar_produtos()

        try:

            codigo = int(
                input(
                    "\nDigite o código do produto "
                    "(0 para finalizar): "
                )
            )

            if codigo == 0:
                break

            if codigo not in produtos:
                print("Produto não encontrado.")
                continue

            quantidade = int(
                input("Quantidade: ")
            )

            if quantidade <= 0:
                print("Quantidade inválida.")
                continue

            produto = produtos[codigo]

            if venda.adicionar_item(
                produto,
                quantidade
            ):

                print(
                    f"\n{quantidade}x "
                    f"{produto.nome} adicionado!"
                )

            else:

                print(
                    "\nEstoque insuficiente."
                )

        except ValueError:

            print(
                "\nDigite valores válidos."
            )

    if len(venda.itens) == 0:

        print("\nNenhum item foi vendido.")
        return

    venda.exibir_nota()


# ------------------------------------------------------------
# FUNÇÃO: MENU PRINCIPAL
# ------------------------------------------------------------

def menu():

    while True:

        print("\n")
        print("=" * 65)
        print("              SISTEMA DE VENDAS PYTHON")
        print("=" * 65)

        print("1 - Listar produtos")
        print("2 - Cadastrar produto")
        print("3 - Repor estoque")
        print("4 - Realizar venda")
        print("5 - Sair")

        print("-" * 65)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":

            listar_produtos()

        elif opcao == "2":

            cadastrar_produto()

        elif opcao == "3":

            repor_estoque()

        elif opcao == "4":

            realizar_venda()

        elif opcao == "5":

            print("\nSistema encerrado.")
            print("Obrigada por utilizar o sistema! 💜")
            break

        else:

            print(
                "\nOpção inválida."
                " Escolha uma opção de 1 a 5."
            )


# ------------------------------------------------------------
# INÍCIO DO PROGRAMA
# ------------------------------------------------------------

if __name__ == "__main__":

    print("\n")
    print("*" * 65)
    print("       BEM-VINDA AO SISTEMA DE GERENCIAMENTO")
    print("*" * 65)

    menu()