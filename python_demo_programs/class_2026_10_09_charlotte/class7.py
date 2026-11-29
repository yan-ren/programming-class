# print('You enter a dark room with two doors. Do you go through door 1 or door 2')
#
# door = input('Enter a door: ')
# if door == '1':
#     print("There's a giant bear here eating a cheese cake.")
#     print("What do you do?")
#     print("1. Take the cake.")
#     print("2. Scream at the bear.")
#
#     choice = input('Enter your choice: ')
#     if choice == '1':
#         pass

s = 'Arthur'
print(s[0])
print(len(s))
print(s[5])
print(s[len(s) - 1])
print(s[-1])
print(s[0:2])
print(s[3:6])
print(s[1:5])

# i = 1
# while i <= 10:
#     print(i)
#     i = i + 1

# 1 + 2 + 3 + ... + 100
i = 1
s = 0
while i <= 100:
    s = s + i
    i += 1

print(s)

# 2 + 4 + 6 + ... + 100
i = 0
s = 0
while i <= 100:
    if i % 2 == 0:
        s = s + i
    i = i + 1

print(s)