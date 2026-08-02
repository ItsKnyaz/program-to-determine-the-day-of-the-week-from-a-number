#программа для определения дня недели по номеру
DAYS = ("Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс")
while True:
    user_input = input("Напишите номер дня недели(или 'выход' для выхода): ")
    if user_input.lower( ) == "выход":
        print("Пока!")
        break
    try:
        num = int(user_input)
        if 0 < num < 8:
            print(f"День недели: {DAYS[num - 1]}")
        else:
            print("В неделе 7 дней")
    except ValueError:
        print("Это не число")
