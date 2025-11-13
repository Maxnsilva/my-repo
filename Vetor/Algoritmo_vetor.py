lista = [5, 20, 3, 5 , 1 , 3 , 8 , 9 , 12 , 15 , 32 , 25 , 28]
n = len(lista)

print(lista)

for i in range(len(lista)):
    for j in range(0, (len(lista) - i - 1)):
        if lista[j] > lista[j + 1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]
print(lista)
