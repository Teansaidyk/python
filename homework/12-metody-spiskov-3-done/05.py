count = int(input())

first_order = []
for i in range(count):
    first_order.append(input())

second_order = []
for i in range(count):
    second_order.append(input())

if first_order == second_order:
    print("Заказы совпадают")
else:
    print("Заказы разные")
