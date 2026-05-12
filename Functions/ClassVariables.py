class Phone:
    chargeType="C-Type"
    phone_num=0

    def __init__(self,ram,rom):
        self.ram=ram
        self.rom=rom
    def display(self):
        print("Ram: ",self.ram)
        print("Rom: ",self.rom)
        print("Type: ",self.chargeType)
        print("No: ",Phone.phone_num+1)

p=Phone("128GB","8GB")
print(p.ram)
p.display()
