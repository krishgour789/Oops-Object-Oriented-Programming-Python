# s = "krish"
# l = list(s)
# print(l)

# with the  help of these methods swe can create empty list and fill it
'''l = []
n = int(input("Enter Name"))
for i in range(n):
    i = input()
    l.append(i)
print(l)'''



#Inserting Option {With the help of these we can insert any values] 
'''l = [1,2,3,4,5,3,5]
# l.insert(2,34)
print(len(l))
print(l)'''


# Extend
'''opt_1 = ["Krish","Kanha","Prince"]
opt_2 = [1,2,3]
opt_1.extend(opt_2)
print(opt_1)'''


# This Sort is not work because in Python it can not support str and int
''''n=[20,"B",10,"A"]
n.sort()
print(n)'''



# _________________________________List Comprehensions__________________________
# s = [x*x*x for x in range(1,11)]
# print(s)


# s = [x%2==0 for x in range(1,11)]
# print(s)


#_________________________Tuples___________________________
'''a = (1,2,3,4,5)
a.index(5)
print(a)'''



# a = (1,2,3,4,5)
# # print(a.index(2))
# print(a.)


# t = (x*x for x in range(1,20))
# print(list(t))

# class number:
#     def __init__(self,n):
#         self.n = n
#     def __add__(self,other):
#         return self.n+other.n
#     def __sub__(self,other):
#         return self.n-other.n
    
# n = 5
# m = 10
# print(n+m)
# print(n-m)
''''

class A:
    def show(self):
        print("In A")
class B:
    def show(self):
        print("In B")
class C:
    def show(self):
        print("In C")
def show_data(data):
    data.show()
for i in (A(),B(),C()):  #with the help of this we can call all the classes
    show_data(i)'''

# obj1=A()
# show_data(obj1)
# obj2=B()
# show_data(obj2)
# obj3=C()
# show_data(obj3)


from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def show(self):
        print("In  A")
    def display(self):
        print("In display")
class B(A):
    def show(self):
        print("In B")
class C(A):
    def show(self):
        print("In C")
b = B()
c = C()
b.display()
b.show()
c.show()