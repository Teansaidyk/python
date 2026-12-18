count = int(input())
queue = []

for _ in range(count):
    queue.append(input())

if queue:
    print("Первым обслужат:", queue[0])
else:
    print("Очередь пуста")
