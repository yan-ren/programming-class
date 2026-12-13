# a, b, x, y = map(int, input().split())
#
# # side by side
# side_width = a + x
# side_height = max(b, y)
# side_perimeter = 2 * (side_width + side_height)
#
# # above the other
# stacked_width = max(a, x)
# stacked_height = b + y
# stacked_perimeter = 2 * (stacked_width + stacked_height)
#
# print(min(side_perimeter, stacked_perimeter))

a = int(input())
b = int(input())
k = int(input())
t = int(input())
# t == 1 最小，t == 2 第二小

distance = abs(b - a)
giant_hops = distance // k
remaining = distance % k

# 大跳到目标之前，也有可能直接大跳到目标上，如果没到目标上，有小跳到目标
before = giant_hops + remaining

# 多做一次大跳，小跳往回
after = giant_hops + 1 + (k - remaining)

fewest = min(before, after)

if t == 1:
    print(fewest)
elif abs(before - after) == 1:
    print(fewest + 1)
elif k == 2 and giant_hops > 0:
    print(fewest + 1)
else:
    print(fewest + 2)