ticket = input()

train = slice(0, 4)
wagon_class = slice(4, 5)
wagon = slice(5, 7)
seat = slice(7, 8)

print(f"Поезд {ticket[train]}, вагон {ticket[wagon]}, класс {ticket[wagon_class]}, место {ticket[seat]}")
