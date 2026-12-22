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
