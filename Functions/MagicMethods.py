class Book:
    def __init__(self,title,author,num_pages):
        self.title=title
        self.author=author
        self.num_pages=num_pages

    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def __add__(self,other):
        return self.title ==other.title and self.author == other.author
    
    
b1=Book("The Hobbit","J.R.R.Tolkien",310)
b2=Book("Harry Potter","J.K.Rowling",223)
b3=Book("The Lion","C.C.Lewis",172)

print(b1)
print(b1==b2)
print(b2<b3)