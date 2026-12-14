count = int(input())
a = []

for i in range(count):
    a.append(int(input()))

new_number = int(input())

b = a.copy()
c = a

print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)

c.append(new_number)

print("a:", a)
print("b:", b)
print("a == b:", a == b)
