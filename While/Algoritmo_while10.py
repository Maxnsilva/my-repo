num = int(input("digite um número entre 1 e 9: "))
i = 1
if num >9 or num <1:
        print(f"o número {num} é inválido.")
while i <= 9 :
        print(str(i)*i)
        i += 1
