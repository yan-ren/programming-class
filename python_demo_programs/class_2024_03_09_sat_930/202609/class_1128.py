# def balance_costs(levels, center):
#     costs = [0]
#     total = 0
#     left = center - 1
#     right = center + 1
#
#     while left >= 0 and right < len(levels):
#         total += abs(levels[left] - levels[right])
#         costs.append(total)
#         left -= 1
#         right += 1
#
#     return costs
#
# print(balance_costs([8, 2, 6, 5, 13], 2))

# 2023 S2
n = int(input())
heights = list(map(int, input().split()))

best = [float('inf')] * (n + 1)
best[1] = 0

def expend(heights, left, right, best):
    n = len(heights)
    length = right - left + 1
    total = 0

    while left >= 0 and right < n:
        total += abs(heights[left] - heights[right])
        if total < best[length]:
            best[length] = total

        left -= 1
        right += 1
        length += 2

# odd length
for center in range(1, n - 1):
    expend(heights, center - 1, center + 1, best)

# even length
for left_center in range(n - 1):
    expend(heights, left_center, left_center + 1, best)

print(*best[1:])