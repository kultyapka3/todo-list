from django import template

register = template.Library()

@register.filter
def pluralize_ru(value, arg):
    """
    Склоняет слово в зависимости от числа по правилам русского языка.
    Аргумент arg должен быть в формате: 'форма_1,форма_2_4,форма_5'
    Пример: pluralize_ru(count, 'задача,задачи,задач')
    """
    try:
        value = int(value)
    except (TypeError, ValueError):
        return arg.split(',')[2]  # возвращаем форму для "5 и более"

    # Последняя цифра
    last_digit = value % 10
    # Последние две цифры
    last_two_digits = value % 100

    # Исключения: 11–14, 111, 112 и т.д.
    if 10 < last_two_digits < 20:
        return arg.split(',')[2]  # "задач"
    elif last_digit == 1:
        return arg.split(',')[0]  # "задача"
    elif 2 <= last_digit <= 4:
        return arg.split(',')[1]  # "задачи"
    else:
        return arg.split(',')[2]  # "задач"