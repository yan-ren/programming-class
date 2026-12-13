from traceback import print_tb

# text = 'hello,welcome home'
#
# result = text.split() # string -> list
# print(result)
# print(text)

# list ->  string
# words = ['hello', 'welcome', 'home']
# text = ','.join(words)
# print(text)
#
# text = 'hello'
# print(text.index('l'))
# print(text.upper())
#
# text = 'hello1!@##$$%'
# print(text.islower())
#
# text = 'hello'
# print(text.isalpha())
# text = 'hello123'
# print(text.isalpha())
#
# text = '12321'
# print(text.isdigit())
# text = '12321a'
# print(text.isdigit())

# 2D list
# numbers = [[1, 2, 3], [1, 2], [9]]

# example, find which sub list has the smallest sum
# largest = numbers[0][0]
# largest_sublist = []
# for sublist in numbers:
#     s = sum(sublist)
#     if s > largest:
#         largest = s
#         largest_sublist = sublist
#
# print(largest)
# print(largest_sublist)

students = {"name": "Tom", 'age': 19}
# print(students['schoolname'])
# print(students.get('schoolname'))
# loop by key
for k in students.keys():
    print(k)
    print(students[k])

# loop by value
for v in students.values():
    print(v)

# loop by key / value
for k, v in students.items():
    print(k, v)

'''
exercise:
given a list of inventory transaction, each item represent one device
is borrowed or returned, e.g. ["add", "camera", 4] means 4 cameras are return
["borrow", "camera", 2], 2 cameras are return
["add", "camera", 1], 1 camera are return

write a function track_inventory that processes the transaction list and return the final inventory dictionary

transactions = [
    ["add", "camera", 4],
    ["borrow", "camera", 2],
    ["borrow", "camera", 3],
    ["add", "tripod", 2],
    ["borrow", "projector", 1],
    ["add", "camera", 1],
    ["borrow", "tripod", 2],
]

expect to return 
{'camera': 3, 'tripod': 0}

Under the exercise’s rules, the expected output is `{'camera': 3, 'tripod': 0}`. Here’s the inventory after each transaction.

explanation
| Transaction | Inventory |
|---|---|
| Add 4 cameras | `{'camera': 4}` |
| Borrow 2 cameras | `{'camera': 2}` |
| Borrow 3 cameras | `{'camera': 2}` — skipped because only 2 are available |
| Add 2 tripods | `{'camera': 2, 'tripod': 2}` |
| Borrow 1 projector | `{'camera': 2, 'tripod': 2}` — skipped because no projector was added |
| Add 1 camera | `{'camera': 3, 'tripod': 2}` |
| Borrow 2 tripods | `{'camera': 3, 'tripod': 0}` — the zero-stock entry is kept |
'''
def track_inventory(transactions):
    inventory = {}
    for transaction in transactions:
        couting = inventory.get(transaction[1], 0)
        if transaction[0] == 'add':
            inventory[transaction[1]] = couting + transaction[2]
        elif transaction[0] == 'borrow':
            if couting >= transaction[2]:
                inventory[transaction[1]] = couting - transaction[2]

    return inventory

