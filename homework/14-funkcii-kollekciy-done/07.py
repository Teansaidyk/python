n = int(input())
items = []
for _ in range(n):
    items.append(int(input()))

empty = False
for idx, val in enumerate(items, start=1):
    if val == 0:
        print(idx)
        empty = True

if not empty:
    print("Пустых позиций нет")
