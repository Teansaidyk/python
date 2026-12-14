count = int(input())
purchases = []

for i in range(count):
    purchases.append(input())

del purchases[-1]

print(purchases)
