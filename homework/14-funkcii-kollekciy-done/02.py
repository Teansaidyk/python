n = int(input())
logs = []
for _ in range(n):
    logs.append(input())

for row in reversed(logs):
    print(row)
