n, k = map(int, input().split())
stickers = list(map(int, input().split()))

counts = [0] * (k + 1)

for i in range(n):
    type_id = stickers[i]
    counts[type_id] += 1

albums = min(counts[1:])

unused = []

for type_id in range(1, k + 1):
    if counts[type_id] > albums:
        unused.append(type_id)

print(albums)
print(*unused)