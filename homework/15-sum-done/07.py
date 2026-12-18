count = int(input())
temps = []

for _ in range(count):
    temps.append(int(input()))

average = sum(temps) / count
warmer = []

for temp in temps:
    warmer.append(temp > average)

print("Дней теплее среднего:", sum(warmer))
