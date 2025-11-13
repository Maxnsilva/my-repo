nota = int(input("digite uma nota entre 1 e 10: "))

while nota >10 or nota <1:
    print("Não registrada")
    nota = int(input("digite outra nota(entre 1 e 10): "))

if nota >=1 or nota <10:
    print("Nota Registrada.")
