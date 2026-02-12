class Estoque:
    def __init__(self):
        self.produtos = {}

    def entrada(self):
        codigo = input("Código do produto: ")
        nome = input("Nome do produto: ")
        quantidade = int(input("Quantidade: "))
        local = input("Local seguro de armazenamento: ")

        if codigo in self.produtos:
            self.produtos[codigo]["quantidade"] += quantidade
        else:
            self.produtos[codigo] = {
                "nome": nome,
                "quantidade": quantidade,
                "local": local
            }

        print("✔ Entrada registrada com sucesso!\n")

    def saida(self):
        codigo = input("Código do produto: ")
        quantidade = int(input("Quantidade de saída: "))

        if codigo in self.produtos and self.produtos[codigo]["quantidade"] >= quantidade:
            self.produtos[codigo]["quantidade"] -= quantidade
            print("Saída registrada com sucesso!\n")
        else:
            print("Erro: estoque insuficiente ou produto não encontrado.\n")

    def listar(self):
        print("\nESTOQUE ATUAL")
        for codigo, dados in self.produtos.items():
            print(f"Código: {codigo} | Produto: {dados['nome']} | "
                  f"Qtd: {dados['quantidade']} | Local: {dados['local']}")
        print()


class Logistica:
    def __init__(self, estoque):
        self.estoque = estoque

    def montar_kit(self):
        print("\nMontagem de Kit")
        codigo = input("Código do produto: ")
        quantidade = int(input("Quantidade para o kit: "))
        self.estoque.saida()

    def entrega(self):
        cliente = input("Nome do cliente: ")
        print(f"Entrega registrada para {cliente}\n")


def menu():
    print("===== SISTEMA DE ESTOQUE E LOGÍSTICA =====")
    print("1 - Entrada de Mercadoria")
    print("2 - Saída de Mercadoria")
    print("3 - Listar Estoque")
    print("4 - Montar Kit")
    print("5 - Registrar Entrega")
    print("0 - Sair")


estoque = Estoque()
logistica = Logistica(estoque)

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        estoque.entrada()
    elif opcao == "2":
        estoque.saida()
    elif opcao == "3":
        estoque.listar()
    elif opcao == "4":
        logistica.montar_kit()
    elif opcao == "5":
        logistica.entrega()
    elif opcao == "0":
        print("Sistema finalizado.")
        break
    else:
        print("Opção inválida.\n")
