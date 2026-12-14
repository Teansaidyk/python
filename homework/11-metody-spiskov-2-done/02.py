count = int(input())
queue = []

for i in range(count):
    queue.append(input())

called_client = queue.pop(0)

print("Вызван:", called_client)
print(queue)
