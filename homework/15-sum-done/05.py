count = int(input())
weights = []

for _ in range(count):
    weights.append(float(input()))

total_weight = sum(weights)
print(f"Общий вес: {total_weight:.2f} кг")
