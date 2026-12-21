students =["ali", "sara", "omar"]
name=input("Enter name : ")
Name=name.lower()
print(Name)
students.insert(1, Name)
print(students)
students.pop()
print(students) 
length=len(students)
print(length)
if("sara" in students) :
    print("Found")
    print(students.index("sara"))

else :
    print("Not found")


    
