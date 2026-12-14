raw_date = input()

year = slice(0, 4)
month = slice(4, 6)
day = slice(6, 8)

print(f"{raw_date[day]}.{raw_date[month]}.{raw_date[year]}")
