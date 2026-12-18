count = int(input())
names = []

for _ in range(count):
    names.append(input())

for number, name in enumerate(names, start=1):
    print(f"{number}. {name}")