n=10

a=0
b=1

for i in range(n):
    print(a)

    c=a+b
    a=b
    b=c


n=7

if n <=1:
    print("not a prime number")
else:
    for i in range(2, n):
        if n% i==0:
            print("not a prime numbe")
            break
        else:
            print("prime number")




num=[10,20,30,40,50]

largest=num[0]

for num in num:
    if num > largest:
        largest=num




