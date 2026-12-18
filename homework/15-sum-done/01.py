count = int(input())
prices = []

for _ in range(count):
    prices.append(int(input()))

total = sum(prices)
print("Итого:", total)
