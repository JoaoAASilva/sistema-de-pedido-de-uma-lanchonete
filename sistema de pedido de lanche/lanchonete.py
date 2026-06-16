hamburguer = 15
batata = 10 
refrigerante = 6

menu = ["hamburguer 15 reais", 
        "batata 10 reais", 
        "refrigerante 6 reais"]

total = 0

cardapio = []
nome = input("Ola, Qual seu nome?: ")
print("=="*20)
pedidos = int(input(f"Então {nome}, quantos pedidos você deseja realizar hoje?: "))
print("=="*20)

for i in range(pedidos):# o for aqui vai sevir para repetir a quantidade do pedido do clientes
    lanches = input("qual lanches voce vai querer?: ")

    if lanches == "hamburguer":
        total += hamburguer
        cardapio.append([lanches, hamburguer])
    elif lanches == "batata":
        total += batata
        cardapio.append([lanches, batata])
    elif lanches == "refrigerante":
        total += refrigerante
        cardapio.append([lanches, refrigerante])
    else:
        print("esse lanche nao tem no menu por favor, verifique o menu")
        print(menu)
print("\033[34m ===NOTINHA DA COMPRA=== \033[m")
print("Nome do cliente: "+nome)
print("\033[32m ===VALOR DOS LANCHES=== \033[m")
for item, valor in cardapio: # aqui vai exibir todos os pedidos e valores de cada lanche
    print(f"{item.capitalize():<15} - {valor}")
print(f"total da compra foi R$:{total}")



