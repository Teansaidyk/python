count = int(input())
scores = []

for i in range(count):
    scores.append(int(input()))

best_scores = sorted(scores, reverse=True)[:3]

print("Лучшие:", best_scores)
print("Исходный:", scores)
