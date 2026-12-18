nickname = input()
city = input()
phone = input()
email = input()

display_nick = nickname or "аноним"
display_city = city or "не указан"
contact = phone or email or "нет контактов"

print("Ник:", display_nick)
print("Город:", display_city)
print("Контакт:", contact)
