count = int(input())
empty_count = 0

for _ in range(count):
    amount = int(input())
    if not amount:
        empty_count += 1

print("Закончилось позиций:", empty_count)
