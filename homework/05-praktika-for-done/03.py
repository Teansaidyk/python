count = int(input())
fives = 0

for i in range(count):
    grade = int(input())
    if grade == 5:
        fives += 1

print("Пятёрок:", fives)
