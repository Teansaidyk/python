prices = [120, 80, 450, 45, 990, 300, 75]
total_cost = 0

for index in range(0, len(prices), 2):
    print(prices[index])
    total_cost += prices[index]

print("Сумма:", total_cost)
