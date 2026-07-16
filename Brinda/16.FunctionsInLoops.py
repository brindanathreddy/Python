#break function in loops
print ('output of "break" function')
names=["Maria", "Jhon", "Ramesh", " ", "Nisha"]
for name in names:
    if name==" ":
        print('Empty value detected....')
        break
    print(f"Name={name}")

# continue function in loops
print("output of 'continue' function")
names=["Maria", "Jhon", "Ramesh", " ", "Nisha"]
for name in names:
    if name==" ":
        print('Empty value detected....')
        continue
    print(f"Name={name}")

# pass function in loops
print("output of 'continue' function")
names=["Maria", "Jhon", "Ramesh", " ", "Nisha"]
for name in names:
    if name==" ":
        pass
    print(f"Name={name}")
    
    
    #Todo:check if there is an unknown name 
    #'pass' function is used temporarily,not final.






