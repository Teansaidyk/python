first_count = int(input())
first_branch = []
for i in range(first_count):
    first_branch.append(int(input()))

second_count = int(input())
second_branch = []
for i in range(second_count):
    second_branch.append(int(input()))

first_branch.extend(second_branch)

print(first_branch)
print("Всего:", len(first_branch))
