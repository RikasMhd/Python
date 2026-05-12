#in python private variable is defined as ex:"__add"
#protected="_add"
class Company():
    def __init__(self):
        self.__companyName="google"

    def companyName(self):
        print(self.__companyName)

c1=Company()
c1.__companyName="gooooogle"#don't Access or modify
c1.companyName();