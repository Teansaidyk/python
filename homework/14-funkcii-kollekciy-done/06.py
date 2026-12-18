n = int(input())
stops = []
for _ in range(n):
    stops.append(input())

print(*stops, sep=" - ")
print(*reversed(stops), sep=" - ")
