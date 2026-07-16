#Check for even numbers

numbers=[2,6,3,3,11]
for number in numbers:
    
    if int(number) % 2 == 0:
        print(f'even number found:{number}')
        break
else:
    print('Loop is completed.')
