n = int(input())
hot = []
for _ in range(n):
    t = int(input())
    hot.append(t > 30)
print("Жара была" if any(hot) else "Жары не было")
