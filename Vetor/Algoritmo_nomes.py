nome0 = [str(input("informe um nome: ")), str(input("informe um nome: ")), str(input("informe um nome: "))]


contagemA = 0
contagemE = 0

for i in range(len(nome0)):
    for letra in nome0[i]:
        if letra == "a":
            contagemA += 1
        elif letra == "e":
            contagemE += 1
print(f"Os nomes {nome0} contém {contagemA} letras A e {contagemE} letras E.")