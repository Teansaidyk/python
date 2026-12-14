sales = [int(input()), int(input()), int(input()), int(input()), int(input()), int(input())]
growth_days = 0

for index in range(1, len(sales)):
    if sales[index] > sales[index - 1]:
        growth_days += 1

print("Дней роста:", growth_days)
