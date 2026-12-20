base_salary =500;
print("base salary =", base_salary)
overtime_hours = int(input("Enter overtime hours: "))
print("overtime_hours =", overtime_hours)
overtime_pay = overtime_hours*7.5
print("overtime pay = ", overtime_pay)
total_salary = base_salary+ overtime_pay
print("total salary = ", total_salary)
gets_bonus = overtime_hours>=10;

print(gets_bonus)
if (gets_bonus==True) : 
    total_salary+=50
    print("+50JOD")
else :
    print("No bonus")

print ("Final total salary = ", total_salary)
print(type(total_salary))


