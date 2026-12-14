count = int(input())
answers = []

for i in range(count):
    answers.append(input())

removed_answer = answers.pop()

print("Убран:", removed_answer)
print(answers)
