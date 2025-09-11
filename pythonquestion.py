
 # ___________________Exception Handling__________
# try:
#     x = int("Hello")
# except ValueError:
#     print("Ops This is a String")


# try:
#     x = int("hello")   # trying to convert text into number
# except ValueError:
#     print("Oops! That’s not a number.")



# ______________________ Generator____________
# def gen(n):
#     yield n
# a =gen(5)
# print(next(a))

def gen(n):
    for i in range(n):
        yield i
a = gen(5)
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))


#___________________Super Class__
class parent:
    def __init__(self,name,age):
        self.name = name
        self.age = age
class child(parent):
    
    def show(self):
        super().__init__()
        print(f"My name is {self.name} and my age is {self.age}")
a = child("Ankit",22)
a.show()

# access specifiers
