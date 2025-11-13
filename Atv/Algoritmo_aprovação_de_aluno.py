#Algoritmo para responder se o aluno está aprovado ou reprovado.
nota1 = int (input("Digite sua nota do primeiro bimestre:"))
nota2 = int (input("Digite sua nota do segundo bimestre:"))
nota3 = int (input("Digite sua nota do terceiro bimestre:"))
nota4 = int (input("Digite sua nota do quarto bimestre:"))

media = (nota1+nota2+nota3+nota4) /4
if media >= 7:
    print("Você está aprovado 😎")
else:
    print("Você está reprovado 🫤")
