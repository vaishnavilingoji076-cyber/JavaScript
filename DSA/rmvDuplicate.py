numbers=[10,20,30,40,50,40,30,20]

unique=[]

for num in numbers:
    if num not in unique:
        unique.append(num)

print(unique)