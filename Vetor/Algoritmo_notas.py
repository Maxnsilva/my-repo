
alunos = []
notas1 = []
notas2 = []
media = []
situacao = []

for i in range(6):
    alunos.append (str(input("digite o nome do aluno: ")))
for i in range(6):
    notas1.append (float(input("digite a nota um do aluno: ")))
for i in range(6):
    notas2.append (float(input("digite a nota dois do aluno: ")))
total = notas1 + notas2 
media = (notas1 + notas2) / total
if media < 5:
    print("reprovado")

