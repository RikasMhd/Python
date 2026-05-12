import time

def full_name(first,last):
    first=first.capitalize()
    last=last.capitalize()
    return first+" "+last
print(full_name("Mohammed","Rikas"))

def count(end,start):
    for x in range(start,end+1):
        print(x)
        time.sleep(1)
    print("DONE!")
count(30,15)
