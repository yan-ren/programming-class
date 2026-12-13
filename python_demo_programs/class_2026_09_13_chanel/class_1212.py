# functions
# input parameter
# return
# write a function which takes a list of numbers, return the median
def find_median(numbers):
    # sorted_numbers = sorted(numbers)
    numbers.sort()
    if len(numbers) % 2 == 1:
        return numbers[len(numbers) // 2]
    else:
        return (numbers[len(numbers) // 2] + numbers[len(numbers) // 2 - 1] ) / 2

# 2d list

# dictionary

# collections method
# string, list

# a = [1, 3, 4]
# b = a.copy()
# print(b)
# a[0] = 10
# print(b)

a = [1, 3, 3, 4]
# b = a
# print(b)
# a[0] = 10
# print(b)
#
# # print(a.count(30))
# if 30 in a:
#     print(a.index(30))

# a.insert(1, 30)
# print(a)
# a.pop()
# print(a)
# a.remove(3)
# print(a)