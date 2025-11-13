
idade = int(input("digite sua idade: "))


def maior():
    if idade >=18:
        return print("Maior de idade")
    elif idade <18 and idade >0:
        return print("Menor de idade")
    elif idade <0:
        return print("Você não existe.")
maior()