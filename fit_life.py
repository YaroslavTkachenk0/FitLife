# Проект FitLife - MVP версия 1.0
WATER_PER_KG = 30
ML_TO_L = 1000


def main():
    """Первый запуск FitLife."""
    # Знакомство
    print("Добро пожаловать в FitLife!\n"
          "Я твой персональный помощник по здоровому образу жизни.\n"
          "Для получения рекомендаций по здоровью, "
          "заполни следующие данные о себе.", end="\n\n")

    # Сбор данных
    user_name = input("Введите имя. Например: Иван\n")
    while True:
        try:
            user_age = int(input("Введите возраст. Например: 18\n"))
            break
        except ValueError:
            print("Ошибка! Были введены некорректные данные.\n")

    while True:
        try:
            user_weight = float(input("Введите вес в килограмах. "
                                      "Например: 65.5\n").replace(",", "."))
            break
        except ValueError:
            print("Ошибка! Были введены некорректные данные.\n")

    while True:
        try:
            user_height = float(input("Введите рост в метрах. Например: 1.75\n"
                                      ).replace(",", "."))
            break
        except ValueError:
            print("Ошибка! Были введены некорректные данные.\n")

    # Расчёт индекса массы тела с округлением
    # Формула ИМТ: вес разделить на (рост в квадрате)
    bmi = round(user_weight / (user_height ** 2), 1)

    # Подсчет нормы воды
    water_ml = user_weight * WATER_PER_KG  # расчёт нормы воды в миллилитрах
    water_l = water_ml / ML_TO_L  # перевод с мл в л

    return user_name, user_age, bmi, water_l


if __name__ == "__main__":
    user_name, user_age, bmi, water = main()
    # Вывод красивого результата
    print(f"\nОтчет для пользователя: {user_name} ({user_age} г.)\n"
          f"Твой Индекс Массы Тела: {bmi}\n"
          f"Рекомендуемая норма воды: {water:.2f} л. в день\n\n"
          "Расчет окончен. Будьте здоровы!")
