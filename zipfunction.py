# ____________________what is ZIP Function____________________
# The zip() fnction is a built-in function in python that makes 
# it easy to combile two or more iterables (like lists or tuples)
# into a singlle itrable of tuples
'''
names = ["Alice", "Bob", "Charlie"]
scores = [85, 90, 95]

combined = zip(names, scores)
print(list(combined))'''
# output: [('Alice', 85), ('Bob', 90), ('Charlie', 95)]

# In this example, the zip() function combines the names and scores lists into a single iterable of tuples,
# where each tuple contains a name and its corresponding score.
# You can also use the zip() function with more than  two iterables:
'''names = ["alice","bob","charlie"]
scores = [45,45,43]
ages = [20,14,43]
combined = zip(names,scores,ages)
print(tuple(combined))'''



#__________________________________Pickle methods _______________
# import pickle

# # Your data
# data = {"name": "Krish", "age": 21}

# # Save to file
# with open("data.pkl", "wb") as f:
#     pickle.dump(data, f)

# # Load back
# with open("data.pkl", "rb") as f:
#     loaded = pickle.load(f)
# print(loaded)   # {'name': 'Krish', 'age': 21}

# import pickle

# # Your game progress
# game_progress = {
#     "name": "Player1",
#     "level": 5,
#     "health": 80,
#     "weapons": ["gun", "grenade"]
# }

# # Save (pickle) progress
# with open("savegame.pkl", "wb") as f:
#     pickle.dump(game_progress, f)

# print("Game progress saved!")

# # Later... Load (unpickle) progress
# with open("savegame.pkl", "rb") as f:
#     loaded_progress = pickle.load(f)

# print("Game progress loaded:", loaded_progress)




# ____________________Random Module_________________
# import random
# while True:
#     frinds = ["Ankit","Krish","Rohan","Rahul"]
#     c = random.choice(frinds)
#     if c == "Krish":
#         print(f"Wow {c} is selected")
#     else:
#         print(f"{c} is wrong")
#     if input("Do you want to continue ? (y/n)" ).lower() !='y':
#         break
   
# import random

# while True:
#     friends = ["Ankit", "Krish", "Rohan", "Rahul"]
#     c = random.choice(friends)

#     if c == "Krish":
#         print(f"Wow {c} is selected")
#     else:
#         print(f"{c} is wrong")

#     if input("Do you want to continue ? (y/n): ").lower() != 'y':
#         break




#_________________date_time________________________
import datetime 
# now = datetime.datetime.now()
# print("The Cureent time is " ,now.now())


# today = datetime.date.today()
# print(today)


# now = datetime.datetime.now()
# print(now.year)
# print(now.month)
# print(now.day)