schedule = ["Математика", "Физика", "История"]
extra_lesson = input()

draft = schedule.copy()
draft.append(extra_lesson)

print("Основное:", schedule)
print("Черновик:", draft)
