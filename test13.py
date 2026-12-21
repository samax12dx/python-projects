tawjihi_avg=float(input("Enter your avg= "))
exam_score=int(input("Enter your exam score= "))
desired_major=input("Enter your desired major : ")
desired_major.lower()
is_accepted=(tawjihi_avg>=80 and exam_score>=60) and (desired_major=="AI" or desired_major=="data science") 
if(is_accepted) :
    print("Accepted")
else :
    ("Not accepted")