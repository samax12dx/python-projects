temps= (22,28,31,25,28,19)
maxtemps=max(temps)
print("max temps = ", maxtemps)
mintemps=min(temps)
print("Min temps = ", mintemps)
print("Count num 28 =", temps.count(28))
x=list(temps)
x[0]=24
y=tuple (x)
print("temps =", temps)

if (maxtemps-mintemps>10) :
    print("High Variation")

else :
    print("Stable Weather")
