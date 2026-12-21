sentence=input("Enter your sentence : ")
sentence=sentence.strip()
sentence=sentence.replace("bad" , "good" )
first=sentence[:6]
last=sentence[-6:]
if(len(sentence)>=20) :
    print("Long Sentence")
else :
    print("Short Sentence")