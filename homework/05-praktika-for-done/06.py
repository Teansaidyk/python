code = input()
big_digits = 0

for digit in code:
    if int(digit) > 6:
        big_digits += 1

print("Цифр больше 6:", big_digits)
