print("===== CARDAPIO =====")
print("1-batata maluca = 14$")
print("2-guaravita + hamburguer = 18$")
print("3-hamburguer + batata maluca = 22$")

numero=int(input("escolha sua comida no cardapio,diginta um numero ="))
print("vc escolheu numero",numero)
if numero==1:
    print("VC ESCOLHEU BATATA MALUCA DE 14$")
    PRECO=14
elif numero==2:
    print("VC ESCOLHEU GUARAVITA + HAMBURGUER DE 18$")
    PRECO=18
elif numero==3:
    print("VC ESCOLHEU HAMBURGUER + BATATA MALUCA DE 22$")
    PRECO=22
else:
    print("NAO TEM ESSE NUMERO NO CARTAPIO")
    PRECO=0

quantidade=int(input("quantos vc quer = "))
total=PRECO * quantidade
print("total",total,"$")