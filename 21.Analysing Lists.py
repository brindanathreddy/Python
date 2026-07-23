# In this we are going to learn 4 functions that are used to analyze lists in Python. These functions are: max(), min(), sum(), and len().
#1.max()
numbers = [50, 20, 69, 43, 56, 90, 12]
print("Highest value:", max(numbers))

#2.min()
print("Lowest value:", min(numbers))

#3.sum()
print("Sum:", sum(numbers))

#4.len()
print("Length:", len(numbers))
#---------------------------------------------------------------------------------------------------------------------------------

#Now let us learn how to do comoleteness and existance check .
#we can do this by using any() and all() functions.

#1. any()
numbers = [0, 0, 0, 0, 1]
print("Any value is True:", any(numbers)) #

#2. all()
numbers = [1, 1, 1, 1, 1]
print("All values are True:", all(numbers)) 

#Same with the strings in the list .
names = ["Alice", "Bob", "Charlie", ""]
print("Any name is not empty:", any(names)) # True because there are non-empty strings
print("All names are non-empty:", all(names)) # False because there is an empty string
#--------------------------------------------------------------------------------------------------------------------------------

# Now let us learn how to search and count the occurence of an element in a list using index() and count() functions.
#1. index()
numbers = [10, 20, 30,30, 40, 50]
print("Index of '30' :", numbers.index(30)) # Returns the index of the first occurrence of 30 in the list  
#Note:we have 2 thirtys in the list but index() returns the index of the first occurrence of 30 only in the list.

#2. count()
numbers = [1, 2, 3, 2, 4, 2, 5]
print("Count of the number '2':", numbers.count(2)) # Returns the number of occurrences of 2 in the list
#---------------------------------------------------------------------------------------------------------------------------------------------

#Now let us learn about how to check for membership and identity in a list using 'in' and 'is' operators.
#1. in operator
numbers = [10, 20, 30, 40, 50]
print("Is 30 in the list?", 30 in numbers) # True because 30 is present in the list
print("Is 60 in the list?", 60 in numbers) # False because 60 is not present in the list    

#2. is operator
list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]
print("list1 is list2:", list1 is list2) # True because list2 is a reference to list1
print("list1 is list3:", list1 is list3) # False because list3 is a different object with the same values as list1
#-------------------------------------------------------------------------------------------------------------------------------

#Now let us learn about comparison operators '<','>','=='