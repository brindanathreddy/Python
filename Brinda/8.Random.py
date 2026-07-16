import random #We import the random module to generate a random number
number=random.randint(1,100) #We generate a random number between 1 and 100 and we use randint to ensure the number is integer and not float.
if number%2==0:
    print(number ,"is an even number")

else:
    print(number ,"is an odd number")
