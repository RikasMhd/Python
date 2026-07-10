name="RIkas mohAmmed fROm srIlanka"
print("Lower: ",name.lower())       #Lower:  rikas mohammed from srilanka
print("Upper: ",name.upper())        #Upper:  RIKAS MOHAMMED FROM SRILANKA
print("Capitalize: ",name.capitalize())    #Capitalize:  Rikas mohammed from srilanka
formatted=f"{name.title()}"
print("First Capital: ",formatted)        #First Capital:  Rikas Mohammed From Srilanka

print("======================")

mobile="90148367521"
masked1=mobile[-2:] #prints last two string
masked2=mobile[:2]  #prints first two strings

masked=mobile[:2]+"*******"+mobile[-2:]
print(masked1)        #(21)
print(masked2)        #(90)
print(masked)         #90*******21

print("======================")

location="valaichenai"
newLocation=location.replace("valaichenai","oddamavadi")
print("Change Location :",newLocation)        #Change Location : oddamavadi

print("======================")
country="   SriLanka       "
print(country.strip())     #Remove Spaces(SriLanka)
print("======================")

word="the trip was amazing and beauty"
print("Length :",len(word.split()))  #count word after space. there ()-means space .if we put a then counts where a comes and count 
print("======================")

msg="Your Uber Id is: UB12345.please note this " #now we seperate uber id.
id1=msg.split(":")[1]
id2=msg.split(".")[0]
id=msg.split(":")[1].split(".")[0].strip()  #split(":")=Split after this,[1]=after this take 1,.split(".")=then split before this,so we take 0.strip()=delete space.output print 1

print(id1)        # UB12345.please note this
print(id2)        #Your Uber Id is: UB12345
print("Id :",id)    #Id : UB12345

print("========================")
promoCode="Use Zomoto code ZOM100 for get offer"
if "ZOM100" in promoCode:
    print("offer applied")        #offer applied

print("========================")

feedback="SL is Good for humanity"
print("Position is :",feedback.find("h"))        #Position is : 15

print("========================")

name1="Mohammed Rikas"
initial1=[name1[0].upper() for name1 in name1.split()]   #comes with array
initial=".".join([name1[0].upper() for name1 in name1.split()]) #"."=between initial what come .we put "."    ,name1.split()=we put in loop and split in where space come.
print(initial1)        #(['M', 'R'])
print(initial)        #M.R

