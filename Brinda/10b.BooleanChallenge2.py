#Task
#check the password is filled, has minimum 8 characters and does not have any space in it and it is atleast 8 characters long

password='12345 678'
print(bool(password) and len(str(password))>=8 and not " " in password)