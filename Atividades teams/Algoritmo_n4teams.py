#Algoritmo que verifica se três lados solicitados podem formar um triângulo, se sim diz o tipo de triângulo
side1 = float(input("insert length of the first side: "))
side2 = float(input("insert length of the second side: "))
side3 = float(input("insert length of the third side: "))
if side1+side2 > side3 and side3+side2 > side1 and side3+side1 > side2:
        print("you can form a triangle")
if side1 == side2 == side3 and side2 == side1 == side3 and side3 == side2 == side1:
        print("your triangle is a equilateral")
elif side2 == side1 and side2 == side3 and side3 == side1:
        print("your triangle is a isosceles")
elif side1 != side2 != side3 and side2 != side1 != side3 and side3!= side1 != side2:
        print("your triangle is a scalene")
else:
    print("you cant form a triangle")