from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def main_menu():
    keyboard = [
        [InlineKeyboardButton("➕ Добавить тренировку", callback_data="add")],
        [InlineKeyboardButton("📊 Статистика", callback_data="stats")],
        [InlineKeyboardButton("🏃 Последняя тренировка", callback_data="last")],
        [InlineKeyboardButton("📋 Все тренировки", callback_data="all")]
    ]

    return InlineKeyboardMarkup(keyboard)


def type_menu():
    keyboard = [
        [InlineKeyboardButton("Длительная", callback_data="long")],
        [InlineKeyboardButton("Интервалы", callback_data="interval")],
        [InlineKeyboardButton("Кросс", callback_data="cross")]
    ]

    return InlineKeyboardMarkup(keyboard)