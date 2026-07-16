
n=5
num=1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(num, end=" ") # Obseve how th changes output of we change  'num' into j or i
        num += 1
    print()
