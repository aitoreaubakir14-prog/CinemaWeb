def select_seat(seats, number):
    if number not in seats:
        return "Мұндай орын жоқ"
    if seats[number]:
        return "Бұл орын брондалған"
    seats[number] = True  # орынды белгілеу
    return "Орын брондалды"