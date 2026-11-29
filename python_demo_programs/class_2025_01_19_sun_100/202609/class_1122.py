'''
isupper()
isdigit()
slicing
'''

# s = 'H'
# print(s.isupper())
#
# s = '2'
# print(s.isdigit())
#
# s = 'abcdef'
# print(s[3:6])

n = int(input())

for _ in range(n):
    code = input()
    letters = []
    total = 0
    i = 0
    while i < len(code):
        if code[i].isupper():
            letters.append(code[i])
            i += 1
        elif code[i].isdigit() or code[i] == '-':
            start = i
            if code[i] == '-':
                i += 1
            while i < len(code) and code[i].isdigit():
                i += 1

            total += int(code[start:i])
        else:
            i += 1

    print(''.join(letters) + str(total))
