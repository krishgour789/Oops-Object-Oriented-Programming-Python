'''The word Polymorphism means “many forms”.
In Python OOP, Polymorphism allows the same method or operator to have different behaviors depending on the object it is acting upon.

👉 In simple words:
One function/method/operator behaves differently with different types of objects.'''

# 🔹 Types of Polymorphism in Python

# There are mainly two ways we use polymorphism:

# 1. Compile-time Polymorphism (Overloading) ❌

# Python does not support traditional method overloading (like Java or C++).

# Instead, Python achieves it using default arguments or *args

# class maths:
#     def show(self,a=0,b=0,c=0):
#         return a+b+c
# obj = maths()
# print(obj.show(5,10))
# print(obj.show(5,10,43))
# print(obj.show(5))\


class animal:
    def speak(self):
        return "animal speak"
class dog(animal):
    def speak(self):
        return "Bhow Bhow"
class cat(animal):
    def speak(self):
        return "Meow Meow"
a = [dog(),cat(),animal()]
for i in a:
    print(i.speak())