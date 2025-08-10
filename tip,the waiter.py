#Welcome to the tip calculator..
def total_calc(amount,tip_per):

    if amount<0 or tip_per<0:
        print("The bill amount and the tip percentage must be positive!")
        return
    ta=amount*(tip_per/100)
    total=amount+ta
    print(f"\nBill Amount: ${amount:.2f}")
    print(f"Tip ({tip_per}%): ${ta:.2f}")
    print(f"Total Amount to Pay: ${total:.2f}")

bill = float(input("Enter the bill amount: $"))
tip = float(input("Enter the tip percentage: "))
total_calc(bill, tip)
print("Thanks for visiting us!")


