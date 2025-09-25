#ATM
b = int(input("Balance: "))
w = int(input("Withdraw:"))

if w > b:
    print("Insufficient balance")
elif w % 100 != 0:
    print("Only 100s")
else:
    print("Ok. Left:", b - w)
    