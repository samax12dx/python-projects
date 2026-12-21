password = input("Enter your pass = ")
score =0
if (len(password)>=8) :
    score+=40
if ('#' in password or '@' in password) :
    score+=30
if (password[0].isupper()) :
    score+=30

if (score==100) :
    strength ="strong"
elif (score>=80) :
    strength ="moderate"
else :
    strength ="weak"


print(f"Score = {score} and Strength = {strength} ")

