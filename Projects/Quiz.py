print("Welcome to the Quiz World!!")
ans=input("Do you ready for Quiz Battle? :")

if ans.lower()!="yes":
    quit()

print("Okay Let's Play!!")
score=0

print("")
print("Quiz 01")
question=input("CPU stand for? ")
if question.lower()=="central processing unit":
    print("Correct")
    score+=1
else:
    print("Incorrect")

print("")
print("Quiz 02")
question=input("RAM stand for? ")
if question.lower()=="random access memory":
    print("Correct")
    score+=1
else:
    print("Incorrect")

print("")
print("Quiz 03")
question=input("ROM stand for? ")
if question.lower()=="read only memory":
    print("Correct")
    score+=1
else:
    print("Incorrect")

print("")
print("Quiz 04")
question=input("GPU stand for? ")
if question.lower()=="graphic processing unit":
    print("Correct")
    score+=1
else:
    print("Incorrect")

print("")
print("Quiz 05")
question=input("PSU stand for? ")
if question.lower()=="power supply unit":
    print("Correct")
    score+=1
else:
    print("Incorrect")

print("You Got "+str(score)+" Correct")
print("You Got "+str((score/5)*100)+" %")