days = int(input())
coldest_temp = int(input())
coldest_day = 1

for day in range(2, days + 1):
    temp = int(input())
    if temp < coldest_temp:
        coldest_temp = temp
        coldest_day = day

print(f"Холоднее всего: {coldest_temp} (день {coldest_day})")
