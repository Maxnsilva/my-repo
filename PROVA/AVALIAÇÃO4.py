temperaturas = [28.5, 30.1, 26.9, 31.8, 27.5, 29.3, 32.0, 25.8]
cont = 0

for numero in range(len(temperaturas)):
    if temperaturas[numero] > 29.0:
        cont += 1
print(f"{cont} dias tiveram uma temperatura acima da média de 29.0C. temperaturas: {temperaturas}.")