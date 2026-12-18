count = int(input())
is_late = []

for _ in range(count):
    delay = int(input())
    is_late.append(delay > 0)

if count == 0:
    print("Доставок нет")
else:
    percent = sum(is_late) / count * 100
    print(f"Просрочено: {percent:.2f}%")
