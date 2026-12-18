count = int(input())
filled_count = 0

for _ in range(count):
    line = input()
    if line:
        filled_count += 1

print("Заполнено:", filled_count)
