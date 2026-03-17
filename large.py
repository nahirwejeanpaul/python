count = [1, 2, 3, 50, 10, 30, 60, 90, 20, 13, 40]
max = count[0]
for number in count:
    if number > max:
        max = number
print("the largest number among", count, "is :", max)
