type_of_user = str (input("are you a guest or one of our associate? "))
age = int (input("enter your age: "))
if type_of_user == "associate":
    on_debit = str (input("paid or on debit? "))
if type_of_user == "guest" and age >= 60 or type_of_user == "associate" and on_debit == "paid":
    print("Acess granted")
elif type_of_user == "guest" and age < 18 or type_of_user == "associate" and on_debit == "on debit":
    print("Acess restricted")
else:
    print("Acess denied")
