phone="+49(176)123-4567" 
print(phone.replace('+', '00').replace('(', '').replace(")",'').replace('-', ''))
#replace() method is used to replace a string with another string. 
# It takes two parameters, the first parameter is the string to be replaced and the second parameter is the string to replace it with. 
# The replace() method returns a new string with all occurrences of the first parameter replaced by the second parameter.