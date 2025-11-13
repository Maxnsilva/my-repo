nota= float(input("Digite uma nota: "))
soma = nota
contanotas = 1
while nota >0:

    nota = float(input("Digite uma nota:"))
    while nota>10:
        print("Nota inválida!")
        nota= float(input("Digite uma nota: "))
    if nota>0:
        soma+=nota
        contanotas += 1
        media = soma / contanotas
print(media)
