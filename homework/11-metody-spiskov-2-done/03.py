count = int(input())
grades = []

for i in range(count):
    grades.append(int(input()))

threes = grades.count(3)

print("Троек:", threes)
