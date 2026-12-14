scores = [int(input()), int(input()), int(input()), int(input()), int(input())]

valid_scores = scores[1:-1]
total_score = 0
for score in valid_scores:
    total_score += score

average_score = total_score / len(valid_scores)
print(f"Итоговая оценка: {average_score:.2f}")
