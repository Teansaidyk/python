n = int(input())
surnames = []
marks = []

for _ in range(n):
    surnames.append(input())
for _ in range(n):
    marks.append(int(input()))

for s, m in zip(surnames, marks):
    print(f"{s}: {m}")
