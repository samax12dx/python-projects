customer_name = input("Enter your name : ")
print (customer_name)
newcustomer_name = customer_name.strip()
print(newcustomer_name)
print(newcustomer_name.title())
unit_price=float(input("Enter unit_price = "))
print(unit_price)
quantity=int(input("Enter quantity = "))
print(quantity)
subtotal=unit_price*quantity
print("subtotal = ", subtotal)
if (subtotal>=100) :
    discount =subtotal*0.15
elif (subtotal>=50) :
    discount=subtotal*0.5
else :
    discount=0.0


    
