revenue = [int(input()), int(input()), int(input()), int(input()), int(input()), int(input())]
even_sum = 0

for index in range(len(revenue)):
    if index % 2 == 0:
        even_sum += revenue[index]

print("Сумма:", even_sum)
