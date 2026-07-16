#Task
# allow the user to enter the website if their username is filled and they are adults
username=input("Enter your username: ")
age= int(input("Enter your age: "))
print(bool(username and age>=18)) 