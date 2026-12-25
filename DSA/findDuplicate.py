
numbers = [10, 20, 30, 10, 40, 20, 50, 30]

seen = []
duplicates = []

for num in numbers:
    if num in seen:
        if num not in duplicates:
            duplicates.append(num)
    else:
        seen.append(num)

print("Duplicate numbers:", duplicates)

