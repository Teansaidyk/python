count = int(input())
is_five = []

for _ in range(count):
    mark = int(input())
    is_five.append(mark == 5)

print("Пятёрок:", sum(is_five))
