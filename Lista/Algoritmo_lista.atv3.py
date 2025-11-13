
list = []

for i in range(1,11,1):
    list.append (int(input(f"insert the {i} value: ")))
menor = list[0]
for i in range(len(list)):
    if list[1] < menor:
        menor = list[i]
print(f"The smallest number is {menor}")