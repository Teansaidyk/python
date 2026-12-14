count = int(input())
prices = []

for i in range(count):
    prices.append(int(input()))

new_price = int(input())

position = 0
while position < len(prices) and prices[position] < new_price:
    position += 1

prices.insert(position, new_price)

print(prices)
