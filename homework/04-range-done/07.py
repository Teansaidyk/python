a = int(input())
d = int(input())
n = int(input())

total_km = 0
for km in range(a, a + n * d, d):
    total_km += km

print(f"Всего: {total_km} км")
