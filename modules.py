# import math
# # print(math.sqrt(16))
# # print(math.pi)
# # print(math.e)
# # print(math.sin(math.pi /2))
# # print(math.log(math.e))
# print(math.factorial(5))



# li = []
# def fun(**a):
#     li.append(a)
#     print(li)
# fun(name="Krish",age=22)

# li = []
# def fun(**a):
#     for i,j in a.items():
#         if age22:
#             li.append(a)
#             print(li)
#         else:
#             print("age must be greater than 30")
# fun(name="Krish",age = 22)

# li = []
# data = {

#     "Krish":22,
#     "Rohit":12,
#     "Sourabh":62,
#     "Princy":42,
#     "Kanha":92,
# }
# def fun(**a):
#     for i,j in a.items():
#         if j>32:
#             print(li.append({i:j}))
#     return li
# print(fun(**data))
    
# li = [1,2,34,4,34,534,76]
# ans = list(filter(lambda x:x>10,li))
# print(ans)

# li = [1,2,3,4,5,6]
# ans = list(map(lambda x:x*x,li))
# print(ans)

# li = ["krish","kanha","gour"]
# upp = list(map(lambda x:x.upp,))

# word = ["krish"]
# ans = list(map(lambda x:len(x),word ))
# print(ans)


# a = [1,2,3,4,5,6,7,8,9,10]
# ans = list(filter(lambda x:x%2==0,a))
# print(ans)


# # a = [23,4,34,76,86,34]
# # ans = list(filter(lambda x:x>50,a))
# # print(ans)

# # a = ["Krish","Gour","Gourav"]
# # ans = list(filter(lambda x:len(x)>5,a))
# # print(ans)

# # a = ["Krish","Gour","Gourav","app"]
# # ans = list(filter(lambda x:'a' in x,a))
# # print(a)

# from functools import reduce
# # li = [1,2,3,4,5,5,6,7]
# # ans = reduce(lambda x,y:x*y,li)
# # print(ans)

# li = [1,2,3,4,5,5,6,7]
# ans = reduce(lambda x,y:x if x>y else y,li)
# print(ans)


# # l = [1,5]
# # ans = reduce(lambda x,y:x*y,li)
# # print(ans)


# li = ["print","hello"]
# ans = reduce(lambda x,y:x+y,li)
# print(ans)


#Constructor
# constructor is a special function which we difine like __init__
# it will automatically called when the object is created we dont have to call it
# constructor is bascially used to assign the value to the data member of the class

class Student:
    myname=None
    age=None
    def __init__(self,name,age):
        Student.myname = name
        Student.myage = age
    
    def show(self):
        print(Student.myname,Student.myage)

obj1 = Student("raj",22)
obj1.show()
obj2 = Student("rahul",23)
obj1.show()
obj2.show()


