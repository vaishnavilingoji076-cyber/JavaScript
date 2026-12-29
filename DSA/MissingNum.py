v=[1,2,4,5]

n=5

expected_sum=n*(n+1)//2

total=0

for i in v:
    total=total+i

missing=expected_sum-total

print(missing)

