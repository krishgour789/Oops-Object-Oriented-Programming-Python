# Question 1 > what is Oops?
# 👉 Ye samajh le ki class = design aur object = us design ka real example.
# Example: Car, BankAccount, Student

'''class student:
    def __init__(self,name,age):  #__init__ = constructor
        self.name = name
        self.age = age
a1 = student("Krish",21)
a2 = student("Rohan",22)      
print(a1.name,a1.age)
print(a2.name,a2.age)'''  

# Step 2: Methods (Functions inside Class)

# 👉 Class ke andar functions = methods hote hain. Ye objects ke actions hote hain.
'''
class dog:
    def __init__(self,name):
        self.name = name
    def bark(self):
        print(f"{self.name} is barking")
a1 = dog("Tommy")
# a1.bark()'''

# Step 3: Encapsulation (Data + Functions ek sath)

# 👉 Ek object apna khud ka data rakhta hai + apne functions use karta hai

'''class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited. Balance: {self.balance}")
    
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"{amount} withdrawn. Balance: {self.balance}")
        else:
            print("Insufficient funds")
a = BankAccount("Krish",100)
a.deposit(100)
a.withdraw(50)
a.withdraw(20)'''


# Inheritance (Properties share karna)

# 👉 Ek class dusre class se features le sakta hai.

'''class Vehicle:
    def __init__(self,name):
        self.name = name
    def start(self):
        print(f"{self.name} started")
class electriccar(Vehicle):
    def charge(self):
        print(f"{self.name} is charging")
a = electriccar("Tesla")
a.start()
a.charge()'''

# Step 5: Polymorphism (Same function, different kaam)

# 👉 Function ek hi naam ka ho, lekin alag objects alag kaam karein

'''class dog:
    def sound(self):
        print("Bark")
class bird:
    def sound(self):
        print("Chirp")
# a = dog()
# b = bird()
# a.sound()
# b.sound()
for animal in [dog(),bird()]:    # ye dono class ke object ko ek sath le rha hai
    animal.sound()'''


# Step 6: Mini Project (OOPs Use Karke)
# 👉 Ek Library System banayenge.

'''class Book:
    def __init__(self,tittle,author):
        self.author = author
        self.tittle = tittle 
class library:
    def __init__(self):
        self.books = []
    def addbook(self,book):
        self.books.append(book)
        print(f"{book.tittle} by {book.author} added to library")
    def showbooks(self):
        for book in self.books:
            print(f"{book.tittle} by {book.author}")
a = library()
b1 = Book("Python","krish")
a.addbook(b1)
a.showbooks()'''


# class A:
#     def show():
#         print("Hello A")
# class B:
#     def show(A):
#         print("Hello B")
# class C:
#     def show(B):
#         print("Hello C")
# class D:
#     def show(C):
#         print("Hello D")
# obj = D()
# obj.show()


import module


