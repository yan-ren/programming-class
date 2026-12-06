input()

project_ids = list(map(int, input().split()))
counter = {}

for project_id in project_ids:
    if project_id in counter:
        counter[project_id] += 1
    else:
        counter[project_id] = 1

result = []
for project_id, count in counter.items():
    if count % 2 != 0:
        result.append(project_id)

result.sort()
print(' '.join(map(str, result)))