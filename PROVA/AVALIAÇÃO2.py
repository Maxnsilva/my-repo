nivel_de_acesso = str(input("Insira seu nível de acesso(A p/adm, P p/premium): "))
pontuacao = int(input("Insira sua pontuação: "))

if nivel_de_acesso == "A" and pontuacao > 749:
    print("Acesso liberado. Bem vindo-(a)!")
elif nivel_de_acesso == "P" and pontuacao > 749:
    print("Acesso liberado. Bem vindo-(a)!")
elif pontuacao < 750:
    print("Acesso Negado: Pontuação insuficiente.")
elif nivel_de_acesso != "A" or "P":
    print("Acesso Negado: Nível de acesso não autorizado.")