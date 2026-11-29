ngoc_candy = input() # 'RRR'
minh_candy = input() # 'RGBB'

ngoc_eat = 0
minh_eat = 0

i = 0
j = 0

while i < len(ngoc_candy) and j < len(minh_candy):
    if ngoc_candy[i] == minh_candy[j]:
        ngoc_eat += 1
        minh_eat += 1
        i += 1
        j += 1
    elif ngoc_candy[i] == 'R' and minh_candy[j] == 'G':
        ngoc_eat += 1
        j += 1
    elif minh_candy[i] == 'R' and ngoc_candy[j] == 'G':
        minh_eat += 1
        i += 1
    elif ngoc_candy[i] == 'G' and minh_candy[j] == 'B':
        ngoc_eat += 1
        j += 1
    elif ngoc_candy[i] == 'B' and minh_candy[j] == 'G':
        minh_eat += 1
        i += 1
    elif ngoc_candy[i] == 'B' and minh_candy[j] == 'R':
        ngoc_eat += 1
        j += 1
    elif ngoc_candy[i] == 'R' and minh_candy[j] == 'B':
        minh_eat += 1
        i += 1

if i < len(ngoc_candy):
    ngoc_eat += len(ngoc_candy) - i

if j < len(minh_candy):
    minh_eat += len(minh_candy) - j

print(ngoc_eat)
print(minh_eat)
# s = 'hello'
#
# for ch in s:
#     print(ch)
#
# i = 0
# while i < len(s):
#     print(s[i])
#     i += 1

# solution 2

rule = {'R': 'G', 'G': 'B', 'B': 'R'}
ngoc_candy = input() # 'RRR'
minh_candy = input() # 'RGBB'

ngoc_eat = 0
minh_eat = 0

i = 0
j = 0

while i < len(ngoc_candy) and j < len(minh_candy):
    if ngoc_candy[i] == minh_candy[j]:
        ngoc_eat += 1
        minh_eat += 1
        i += 1
        j += 1
    elif rule[ngoc_candy[i]] == minh_candy[j]:
        ngoc_eat += 1
        j += 1
    else:
        minh_eat += 1
        i += 1

if i < len(ngoc_candy):
    ngoc_eat += len(ngoc_candy) - i

if j < len(minh_candy):
    minh_eat += len(minh_candy) - j

print(ngoc_eat)
print(minh_eat)