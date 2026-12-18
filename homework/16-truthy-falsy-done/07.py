count = int(input())
answers = []

for _ in range(count):
    answers.append(input())

for number, answer in enumerate(answers, start=1):
    if answer:
        print(f"Первый ответ: №{number}, {answer}")
        break
else:
    print("Все ответы пустые")
