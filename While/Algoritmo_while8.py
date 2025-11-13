"""
termo = número incial
razão = número adicionado a progressão
(multiplicado caso for P.G)
quantidade = limite da progressão
{T=3 R=2 Qtd=6}
     P.A
3 5 7 9 11 13
---------------------
{T=2 R=2 Qtd=4}]
     P.G
2 4 8 16
"""
paorpg = str(input("p.a ou p.g? "))
termo = int(input("termo da progressão: "))
razão= int(input("Razão da progressão: "))
qtd= int(input("Quantidade de termos que deseja exibir: "))

"""P.A"""

if paorpg == "p.a":
    for i in range (0, qtd):
        print (termo)
        termo = termo+razão

"""P.G"""

if paorpg == "p.g":
    for i in range (0,qtd):
        print(termo)
        termo = termo*razão
