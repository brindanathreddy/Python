person=["Alice", 25, "Engineer", "Spain"]#now i want to assaign each ot theese values to a variable it is called unpacking lists
# this is how we usually do it:
name=person[0]
age=person[1]
profession=person[2]
country=person[3]
#this is a long process so we can use single line to unpack lis like shown below:
country, profession, age, name=person
#ensure that the order of the variables is same as the order of the values in the list otherwise .
#go ahead and try printing the variables to see if they have been assigned the correct values
print(country)
print(profession)
print(age)
print(name)

