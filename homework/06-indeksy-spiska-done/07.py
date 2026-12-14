requests = [int(input()), int(input()), int(input()), int(input()), int(input()), int(input())]
repeats = 0

for index in range(len(requests) - 1):
    if requests[index] == requests[index + 1]:
        repeats += 1

print("Повторов подряд:", repeats)
