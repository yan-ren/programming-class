# s = 'Arthur'

# print(s[0])
# print(s[1])
# print(s[2])
# print(s[3])
# print(s[4])
# print(s[5])

# i = 0
#
# while i < len(s):
#     print(s[i])
#     i = i + 1

# correct_password = 'python123'
# attempts = 0
# max_attempts = 3
#
# while attempts < max_attempts:
#     guess = input('Enter password:')
#     if guess == correct_password:
#         print('Yes')
#         break
#     else:
#         attempts = attempts + 1
#         print('Incorrect password', max_attempts - attempts, 'attempts left')

import random

correct_number = random.randint(1, 20)
print(correct_number)