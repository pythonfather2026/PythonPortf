from datetime import datetime

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram import Update
from telegram.ext import ContextTypes

from storage import runs, save_runs
from utils import format_pace
from keyboards import main_menu, type_menu


# -------- START --------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я беговой бот")
    await show_menu(update.message)


# -------- MESSAGE --------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    state = context.user_data.get("state")

    if state == "waiting_distance":

        try:
            distance = int(update.message.text)

            context.user_data["distance"] = distance
            context.user_data["state"] = "waiting_time"

            await update.message.reply_text("Введите время в минутах:")

        except ValueError:
            await update.message.reply_text("Введите число!")

    elif state == "waiting_time":

        try:
            time = int(update.message.text)
            date = datetime.now().strftime("%d.%m.%Y")

            run = {
                "type": context.user_data["type"],
                "distance": context.user_data["distance"],
                "time": time,
                "date": date
            }

            runs.append(run)
            save_runs()

            context.user_data.clear()

            await update.message.reply_text("Тренировка сохранена!")

        except ValueError:
            await update.message.reply_text("Введите число!")

        await show_menu(update.message)


# -------- BUTTONS --------
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "stats":
        await stats(update, context)

    elif data == "last":
        await last_run(update, context)

    elif data == "add":
        await add_run_inline(query, context)

    elif data == "all":
        await all_runs(update, context)

    elif data.startswith("delete_"):

        index = int(data.split("_")[1])

        runs.pop(index)

        save_runs()

        await query.message.reply_text(
            "Тренировка удалена!"
        )

        await show_menu(query.message)

    elif data == "long":
        context.user_data["type"] = "Длительная"
        context.user_data["state"] = "waiting_distance"
        await query.message.reply_text("Введите дистанцию:")

    elif data == "interval":
        context.user_data["type"] = "Интервалы"
        context.user_data["state"] = "waiting_distance"
        await query.message.reply_text("Введите дистанцию:")

    elif data == "cross":
        context.user_data["type"] = "Кросс"
        context.user_data["state"] = "waiting_distance"
        await query.message.reply_text("Введите дистанцию:")


# -------- MENU --------
async def show_menu(message):
    await message.reply_text(
        "Выберите действие:",
        reply_markup=main_menu()
    )


# -------- ADD TYPE MENU --------
async def add_run_inline(query, context):

    await query.message.reply_text(
        "Выберите тип тренировки:",
        reply_markup=type_menu()
    )


# -------- STATS --------
async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = update.message or update.callback_query.message

    if len(runs) == 0:
        await message.reply_text("У вас пока нет тренировок")
        return

    total_distance = 0
    total_time = 0

    long_count = 0
    interval_count = 0
    cross_count = 0

    for run in runs:
        total_distance += run["distance"]
        total_time += run["time"]

        if run["type"] == "Длительная":
            long_count += 1
        elif run["type"] == "Интервалы":
            interval_count += 1
        elif run["type"] == "Кросс":
            cross_count += 1

    pace = format_pace(total_time, total_distance)

    text = (
        f"Всего тренировок: {len(runs)}\n"
        f"Общий километраж: {total_distance} км\n"
        f"Общее время: {total_time} мин\n"
        f"Средний темп: {pace} мин/км\n"
        f"Длительных: {long_count} трен.\n"
        f"Интервалов: {interval_count} трен.\n"
        f"Кроссов: {cross_count} трен."
    )

    await message.reply_text(text)
    await show_menu(message)


# -------- ALL RUNS --------
async def all_runs(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = update.message or update.callback_query.message

    if len(runs) == 0:
        await message.reply_text("У вас пока нет тренировок")
        return

    for index, run in enumerate(runs):

        pace = format_pace(run["time"], run["distance"])

        text = (
            f"Тип: {run['type']}\n"
            f"Расстояние: {run['distance']} КМ\n"
            f"Время: {run['time']} МИН\n"
            f"Темп: {pace}\n"
            f"Дата: {run['date']}\n"
        )

        keyboard = [
            [
                InlineKeyboardButton(
                    "❌ Удалить",
                    callback_data=f"delete_{index}"
                )
            ]
        ]

        await message.reply_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    await show_menu(message)


# -------- LAST RUN --------
async def last_run(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = update.message or update.callback_query.message

    if len(runs) == 0:
        await message.reply_text("У вас пока нет тренировок")
        return

    last = runs[-1]
    pace = format_pace(last["time"], last["distance"])

    text = (
        f"Ваша последняя тренировка:\n\n"
        f"Тип: {last['type']}\n"
        f"Дистанция: {last['distance']}\n"
        f"Время: {last['time']}\n"
        f"Темп: {pace}\n"
        f"Дата: {last['date']}\n"
    )

    await message.reply_text(text)
    await show_menu(message)