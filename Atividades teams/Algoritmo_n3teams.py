note1= int(input("insert the first note: "))
note2= int(input("insert the second note: "))
media = (note1+note2) /2
if media >= 7:
    print("your situation: approved")
elif media <= 6.9 and media >= 5:
    print("your situation: academic recovery")
elif media < 5:
    print("your situation: retake")