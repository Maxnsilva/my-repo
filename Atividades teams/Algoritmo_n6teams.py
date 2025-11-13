#Algoritmo para calculo de desconto em compras
value = float(input("Insert the total value of your current purchase: "))
payment = str(input("Select your payment method: (1- fullpayment, 2-creditcard, 3-installments)"))

fullpayment = value*10/100
creditcard = value +1 -1
installments = value*5/100
finalvalue1 = value - fullpayment
finalvalue2 = value + installments

if payment == "fullpayment":
    print("the value of your purchase: ", finalvalue1)
elif payment == "installments":
    print("the value of your purchase: ", finalvalue2)
else:
    print("the value of your purchase: ", value)