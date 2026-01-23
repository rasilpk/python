balance = 1000

while True:
    print("1.Check Balance  2.Deposit  3.Withdraw  4.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance:", balance)

    elif choice == 2:
        amt = int(input("Enter deposit amount: "))
        if amt > 0:
            balance += amt
            print("Deposited. New balance:", balance)
        else:
            print("Invalid amount")

    elif choice == 3:
        amt = int(input("Enter withdraw amount: "))
        if amt > 0 and amt <= balance:
            balance -= amt
            print("Withdrawn. New balance:", balance)
        else:
            print("Invalid or insufficient balance")

    elif choice == 4:
        print("Exiting program")
        break

    else:
        print("Wrong choice")
