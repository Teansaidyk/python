count = int(input())
checks = []

for _ in range(count):
    checks.append(int(input()))

if count == 0:
    print("Чеков нет")
else:
    average = sum(checks) / count
    print(f"Средний чек: {average:.2f}")
