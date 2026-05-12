class laptop:
    def __init__(self):
        self.price=""
        self.processor=""
        self.ram=""
    def display(self):
        print("Price: ",self.price)
        print("Processor : ",self.processor)
        print("Ram : ",self.ram)

hp=laptop()

hp.price=50000
hp.processor="i5"
hp.ram=8
hp.display()