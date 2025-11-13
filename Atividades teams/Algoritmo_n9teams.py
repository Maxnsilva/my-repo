in_account = 20.500
withdraw = float(input("Enter the amount to withdraw: "))
if withdraw > in_account:
    print("Insufficient balance.")
else:
    in_account -= withdraw
    print("Withdrawal successful, your new balance is:", (in_account - withdraw))
if withdraw < 0:
    print("Invalid amount.")
elif withdraw == 0:
    print("No amount withdrawn.")