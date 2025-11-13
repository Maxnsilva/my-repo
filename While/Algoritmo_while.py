sequencia = int(input("insira um número: "))

soma = sequencia

while sequencia != 0:
    sequencia = int(input("Insira o próximo número: "))
    soma += sequencia
print(f"A soma dos números é {soma}")