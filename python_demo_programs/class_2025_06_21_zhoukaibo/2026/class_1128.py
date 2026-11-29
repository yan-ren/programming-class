scores = []

for i in range(5):
    scores.append(int(input()))

d = int(input())

scores.remove(max(scores))
scores.remove(min(scores))

print(sum(scores) * d)