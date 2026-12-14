start = int(input())
stop = int(input())
step = int(input())

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
part = slice(start, stop, step)

print("start:", part.start)
print("stop:", part.stop)
print("step:", part.step)
print(numbers[part])
