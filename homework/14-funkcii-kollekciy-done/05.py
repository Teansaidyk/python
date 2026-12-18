n = int(input())
if n == 0:
    print("Заказов нет")
else:
    paid = []
    for _ in range(n):
        paid.append(input() == "да")
    print("Все оплачены" if all(paid) else "Есть неоплаченные")
