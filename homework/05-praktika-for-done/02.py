stages = int(input())
total_factor = 1

for stage in range(stages):
    factor = int(input())
    total_factor *= factor

print(f"Итого в {total_factor} раз")
