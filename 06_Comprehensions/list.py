menu = [
    "Masala chai",
    "Iced lemon chai",
    "Green tea",
    "Icead Peach Tea",
    "Ginger tea"
]

iced_tea = [my_tea for my_tea in menu if len(my_tea) > 12]

print(iced_tea)