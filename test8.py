student={"age" :20,"name":"major"}
gpa=float(input("Enter gpa = "))
student["gpa"]=gpa
student["gpa"]+=1
print(student)
if (gpa>=3.5) :
    student["status"] ="Honor List"
else :
    student["status"]="Regular"

print(f"Student record -> Age:{student['age']},Name:{student['name']} , Gpa:{student['gpa']} ")
