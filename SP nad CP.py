cp= float(input("Enter Cost Price here: "))
sp= float(input("Enter Selling price here: "))

if cp>sp:
    Loss=cp-sp
    print(f"Loss on the deal is {Loss}.")

elif sp>cp:
    Profit=sp-cp
    print(f"Profit on the deal is {Profit}.")

else:
    print("Invalid input.")

