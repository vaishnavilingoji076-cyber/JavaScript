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


num=121

orignal=num

reversed=0

while num>0:
    digit=num%10
    reversed=reversed*10+digit
    num=num//10

    if orignal==reversed:
        print("palindrome number")
    else:
        print("not a palindrome")
