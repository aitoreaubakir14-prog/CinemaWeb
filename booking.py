def select_seat(seats, number):
    if number not in seats:
        return "Мұндай орын жоқ"
    seats[number] = True  # орынды белгілеу
    return "Орын брондалды"