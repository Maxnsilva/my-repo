def calcular(n1, n2):
   media = (n1+n2)/2
   return media
n1 = int(input("Digite a primeira nota: "))
n2 = int(input("Digite a segunda nota: "))
aluno = str(input("Insira o nome do aluno: "))
if calcular(n1, n2) >=7:
   print(f"O aluno {aluno} foi aprovado com a média de {calcular(n1 ,n2)}.")
else:
   print(f"O aluno {aluno} foi reprovado com a média de {calcular(n1, n2)}.")