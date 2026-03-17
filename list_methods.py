numbers = [1, 2, 5, 3, 4, 5, 3]
# numbers2 = numbers.copy()  # to copy the items in list to another one
# numbers.append(6)  # to add number in a list at the end
# to add number in middle or at the beginning of a list where you pass first the index of where you want to put the number and after you put the number
# numbers.insert(0, 8)
# numbers.remove(5)  # to remove a number in a list
# numbers.clear()  # to remove everything in a list
# numbers.pop()  # to remove the last number in last
# print(numbers.index(5))  # check the existence of an item in a list
# print(5 in numbers)  # check the existence of an item in a list (boolian)
# print(numbers.count(5))  # to count items in a list
# numbers.sort()  # to sort items in a list in ascending order
# numbers.reverse()  # to sort items in a list in descending order
# print(numbers2)
count = []
for num in numbers:
    if num not in count:
        count.append(num)
print(count)
