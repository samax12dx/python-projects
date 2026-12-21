customer={"name":"Ahmad", "point":80,"level":"silver"}
orders=int(input("Enter orders= "))
customer["point"]+=orders*15
if(customer["point"]>=150) :
    print("Gold")
elif(customer["point"]>=100) :
    print("Silver")
else :
    print("Bronze")

backup_customer=customer.copy()
print(customer)
print(backup_customer)