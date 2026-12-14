count = int(input())
records = []

for i in range(count):
    records.append(input())

start = int(input())
end = int(input())

del records[start - 1:end]

print(records)
