'''
variables:
- int
- float
- boolean
- string

int + float
- math in python +-*/, //

boolean
logical operation

string
- index
- functions

if
- if
- if elif
- if elif elif ... else
- nested if

loop
- while
- for

def
- input
- return

collections
- list
- dictionary

remaining
- file io
- matplot
- pandas
- numpy
'''

# s = 'hello'
# print(s[0])
# print(s.upper())
# print(s.count('a'))

# if you have a string, how many ways you can loop through it
s = 'hello'
index = 0
while index < len(s):
    print(s[index])
    index += 1

for ch in s:
    print(ch)

# if you have a list, how many ways you can loop through it
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)

index = 0
while index < len(numbers):
    print(numbers[index])
    index += 1

for index in range(len(numbers)):
    print(numbers[index])


# if you have a dictionary, how many way you can loop through it
d = {'Alice': 32, 'Bob': 33, 'Charlie': 39}
# loop by key
for k in d:
    print(k, d[k])

# loop by value
for v in d.values():
    print(v)

for k, v in d.items():
    print(k, v)

# break, continue
for i in range(10):
    if i == 2:
        break

    print(i)

for i in range(10):
    print(i)