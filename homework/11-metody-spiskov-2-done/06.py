count = int(input())
items = []

for i in range(count):
    items.append(input())

target = input()
position = items.index(target) + 1

print("Позиция:", position)
