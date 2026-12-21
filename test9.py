task=["Study Python", "Solve Quiz"]
newtask=input("Enter new task : ")
task.append(newtask)
print(task)
tracker={"total_tasks" : len(task), "completed" : 0}
tasks_completed=int(input("Enter num of tasks =" ))
tracker["completed"]=tasks_completed
if (tracker["total_tasks"]==tracker["completed"]) :
    status = "All Tasks Completed"
elif(tracker["completed"]>0) :
    status="In progress"
else :
    status="Not started"

print(tracker)
print(status)
