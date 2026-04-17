
valor = int(input("Digite o valor da compra: "))
tem_cupom = (input("Voce e cliente VIP? (s/n): "))

if valor >= 100 or tem_cupom == "s":
    print("Compra com frente gratis")
else:
    print("Compra com frente 14$")