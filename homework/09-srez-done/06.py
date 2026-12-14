workouts = input()

every_second = slice(None, None, 2)
reversed_order = slice(None, None, -1)

print("Через день:", workouts[every_second])
print("С конца:", workouts[reversed_order])
