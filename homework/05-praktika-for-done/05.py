count = int(input())
even_sum = 0

for i in range(count):
    order = int(input())
    if order % 2 == 0:
        even_sum += order

print("Сумма чётных:", even_sum)
