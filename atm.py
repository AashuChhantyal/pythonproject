account_balance = int(input("Enter account balance: "))

withdraw_amount = int(input("Enter withdrawal amount: "))

if account_balance >= 10000000 and withdraw_amount < 10000000 :
    print('Withdrawal Successful')
else:
    print("Transaction Fail")