import random 
n = random.randint(1,10)
a = -1
guess = 0
while a!=n:
    guess+=1
    a = int(input("Enter Your Number :"))
    if a<n:
        print("Your Number is Low")
    else:
        print("your number is high")
print(f"Your {a} is match with {n} after {guess} attemt")