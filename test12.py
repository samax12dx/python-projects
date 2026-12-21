meter_id=input("Enter meter ID = ")
units=int(input("Enter units= "))
if(units<=100) :
    bill=units*0.05
elif(units<=200) :
    bill=(100*0.05)+((units-100)*0.10) 
elif(units>200):
    bill=(100*0.05)+(100*0.10)+((units-200)*0.15) 
print(meter_id.upper())
print(units)
print(bill)
if (bill>20):
    print("High Usage")