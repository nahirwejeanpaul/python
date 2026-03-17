def multipy(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print(multipy(2, 3, 4, 5))
