age=int(input("Enter your age = "))
day_type= input("Enter the day type(weekend/weekday) : ")
price=7.0
if (age<12):
    price-=3.0
elif(age>=60) :
    price-=2.0

if(day_type=="weekend"):
    price+=1.5

print("price", price)
print(type(price))