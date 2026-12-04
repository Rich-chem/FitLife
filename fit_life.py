# Проект FitLife - MVP версия 1.0

# Создаем функцию вывода отчета на экран
def print_report(user_name, user_age, bmi, water_l):
    """Генерирует отчет на основании входных данных"""
    print('=' * 40)
    print(f'ОТЧЕТ ПОЛЬЗОВАТЕЛЯ: {user_name}, {user_age} г.')
    print('=' * 40)
    print(f'Твой индекс массы тела: {bmi}')
    print(f'Рекомендуемая норма воды в день: {water_l} л.')


# Приветствие бота
print('Привет! Я - чат-бот фитнес-трекера FitLife. '
      'Как я могу к тебе обращаться?')
print('Введите свое имя: ')

# Ввод имени в виде строки
user_name = input()

# Запрос возраста (на дальнейшие расчеты не влияет)
print(f'Рад познакомиться, {user_name}! Сколько тебе лет?')

# Ввод возраста в виде целого числа
user_age = int(input())

# Запрос показателей веса и роста
print('Отлично! Теперь, сначала введи свой вес (в килограммах), '
      'затем рост (в метрах, например, 1.75):')

VOL_PER_WEIGHT = 30
COEFF_TO_L = 1000

# Условно бесконечный цикл на случай, если пользователь
# все же введет числа с запятой в качестве разделителя
# Цикл прерывается, когда терминал получает правильные и вес, и рост
while True:
    try:
        user_weight = float(input())
        user_height = float(input())
        break
    except ValueError:
        print('Используйте точку в качестве разделителя')


bmi = round(user_weight / (user_height ** 2), 1)
water_l = round((user_weight * VOL_PER_WEIGHT) / COEFF_TO_L, 2)

print_report(user_name, user_age, bmi, water_l)
print('Расчет завершен. Будьте здоровы!')
