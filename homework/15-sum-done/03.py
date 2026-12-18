balance = int(input())
count = int(input())
operations = []

for _ in range(count):
    operations.append(int(input()))

final_balance = sum(operations, balance)
print("Баланс:", final_balance)
