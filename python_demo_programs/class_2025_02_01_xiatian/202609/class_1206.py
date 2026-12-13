# n = input()
# m = input()
#
# n_score = 0
# m_score = 0
#
# i = 0
# j = 0
#
# while i < len(n) and j < len(m):
#     if n[i] == m[j]:
#         n_score += 1
#         m_score += 1
#         i += 1
#         j += 1
#     elif ((n[i] == 'R' and m[j] == 'G') or (n[i] == 'G' and m[j] == 'B') or
#         (n[i] == 'B' and m[j] == 'R')):
#         n_score += 1
#         j += 1
#     else:
#         m_score += 1
#         i += 1
#
# n_score += len(n) - i
# m_score += len(m) - j
#
# print(n_score)
# print(m_score)
#
#

# s = '3 4 1 2'
# print(list(map(int, s.split())))