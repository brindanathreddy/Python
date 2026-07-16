name="968-Maria" # Task is to clean the string and print the name, role and age in a single line using f-string
role="D@t@ Engineer"
age=27

name=name[4:] # method of slicing
role=(role.replace('@','a').lower()) # method of replacing and changing case
print(f"name:{name}| role:{role}| age:{age}") # using of f-string 
