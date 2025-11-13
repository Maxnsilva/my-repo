linha = int(input("digite o número de linhas: "))
coluna= int(input("digite o número de colunas: "))
matriz = []

for i in range(linha):
    linha = []
    for j in range(coluna):
        valor = int(input(f"insira os valores {i},{j}"))
        linha.append(valor)
    matriz.append(linha)
print(matriz, end="")
print()