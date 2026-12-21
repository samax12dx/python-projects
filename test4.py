prices =[60.0,15.0,40.5,25.0]
a=float(input("Enter number = "))
prices.append(a)
print(prices)
prices[0]=30.0
print(prices)
prices.remove(15.0)
print(prices) 
total=sum(prices)
print(total)
length= len(prices)
print(length)
if (total>100) :
    print("Free Shipping Eligible")
else :
    print("Shipping Fee : 5JOD")