'''
Goal S3
- list
- dictionary
- set
- stack
- queue

algorithm
- two pointers / sliding window
- greedy algorithm
- breath first search / depth first search
'''
# two pointers / sliding window
values = [1, 3, 4, 6, 8, 11]
target = 10

pair = {}
result = []

for i, num in enumerate(values):
    if target - num in pair:
        result.append(pair[target - num])
        result.append(i)
    else:
        pair[num] = i

print(result)

values.sort()

left = 0
right = len(values) - 1

while left < right:
    if values[left] + values[right] > target:
        left += 1
    elif values[left] + values[right] < target:
        right -= 1
    else:
        print(values[left], values[right])

'''
Merge two sorted arrays
You are given two integer arrays a and b, each sorted from smallest to largest. Return a single sorted
array containing every entry from both arrays. Keep repeated values, including duplicates within one
array or across both arrays. Either input array may be empty.

Example input
a = [1, 4, 7], b = [2, 4, 8]
Expected return
[1, 2, 4, 4, 7, 8]
'''