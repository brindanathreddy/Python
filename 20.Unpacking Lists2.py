#In last exercise we unpacked a list into variables. 
# In this we are going to unpack the list into variablele , but we are going to use the * operator to unpack the list into a variable that will hold the remaining items in the list.
person=["Laura", 35, "Doctor","female", "English", "Spain"]#now i want the first and last value in separate variables and the rest of the values in a variable called "others"
name, *others, country=person
print(others)