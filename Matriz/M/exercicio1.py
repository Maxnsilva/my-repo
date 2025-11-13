#conte valores maiores que 10]
#Ler uma matriz 4x4 da entrada do usuário
#Conte quantos valores na matriz são maiores que 10 e imprima essa contagem

matriz = []
cont = []
for i in range(4):
    linha = []
    for j in range(4):
        valor = int(input("Digite o valor da posição [{i}] [{j}]: "))
        linha.append(valor)
        if valor > 10:
            cont += 1
        matriz.append(linha)
print("Matriz lida:")
for linha in matriz:
    print(linha)
print(f"quantidade de valores maiores que 10: {cont}")