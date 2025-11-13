
senha = [str(input("Digite uma senha contendo pelo menos uma número e uma letra maiúscula: "))]
def zoiador():
    while True:
        maiscula = False
        numero = False
        for i in senha:
            if i in "QWERTYUIOPASDFGHJKLZXCVBNM":
                maiscula = True
            elif i in "1234567890":
                numero = True
           
            if maiscula and numero:
                print("Senha Valida!")
                break
            elif maiscula or numero:
                print("Senha Invalida!")
                break
print(zoiador())