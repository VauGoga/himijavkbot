#!/usr/bin/python

# This is a simple echo bot using the decorator mechanism.
# It echoes any incoming text messages.
import asyncio
import os
from fastapi import FastAPI, Request
from telebot.async_telebot import AsyncTeleBot
from telebot import types

bot = AsyncTeleBot(os.environ["himijavk_Telegram_Token"])

app = FastAPI() 

# ---------- ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ----------

def main_menu_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(
        types.KeyboardButton("Начать сначала"),
        types.KeyboardButton("Урок 1"),
        types.KeyboardButton("Урок 2"),
    )
    kb.add(
        types.KeyboardButton("Урок 3"),
        types.KeyboardButton("Узнать про курс"),
    )
    kb.add(
        types.KeyboardButton("Записаться"),
        types.KeyboardButton("Вернуться к урокам"),
    )
    return kb


# ---------- ОБРАБОТЧИКИ ----------

@bot.message_handler(commands=['start'])
async def start(message):
    text = (
        "🔬 Перезагрузка химии\n\n"
        "«Добро пожаловать в мини-курс по химии!\n"
        "Если химия казалась сложной — сейчас мы это исправим.\n"
        "Тебя ждёт перезагрузка ключевых тем: ошибки, логика реакций и задачи.\n"
        "Всё чётко, кратко и понятно.»\n\n"
        "👉 Нажмите кнопку *Начать обучение*"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Начать обучение"))

    await bot.send_message(message.chat.id, text, reply_markup=kb, parse_mode="Markdown")


@bot.message_handler(func=lambda m: m.text == "Начать обучение")
async def start_lesson_1(message):
    text = (
        "🧭 Урок 1 — 5 самых частых ошибок на экзамене и как их избежать\n\n"
        "«Начнём с самого важного.\n"
        "В этом уроке мы разберём 5 ошибок, которые каждый год забирают баллы у учеников.\n"
        "Избавишься от них — и результаты сразу пойдут вверх 📈»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Смотреть Урок 1"))
    kb.add(types.KeyboardButton("Вернуться к началу"))

    await bot.send_message(message.chat.id, text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Смотреть Урок 1")
async def lesson_1_video(message):
    # Когда будет ссылка на YouTube – просто вставь её сюда:
    video_url = "https://youtu.be/VIDEO1"
    await bot.send_message(message.chat.id, f"Вот видео Урока 1:\n{video_url}")

    after_text = (
        "«Отличное начало!\n"
        "Теперь ты знаешь, чего стоит избегать на экзамене.\n"
        "Продолжаем перезагрузку?»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Перейти к Уроку 2"))
    kb.add(types.KeyboardButton("Вернуться к урокам"))

    await bot.send_message(message.chat.id, after_text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Перейти к Уроку 2" or m.text == "Урок 2")
async def lesson_2_intro(message):
    text = (
        "🧪 Урок 2 — Когда реакция идёт, а когда нет\n\n"
        "«Переходим к теме, которая часто вызывает путаницу.\n"
        "Сегодня ты поймёшь простую логику: когда реакция идёт, а когда нет — и почему.\n"
        "Без зубрёжек, только понятные принципы.»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Смотреть Урок 2"))
    kb.add(types.KeyboardButton("Вернуться к урокам"))

    await bot.send_message(message.chat.id, text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Смотреть Урок 2")
async def lesson_2_video(message):
    video_url = "https://youtu.be/VIDEO2"
    await bot.send_message(message.chat.id, f"Вот видео Урока 2:\n{video_url}")

    after_text = (
        "«Супер!\n"
        "Теперь химические реакции станут для тебя предсказуемыми и логичными.\n"
        "Готов закрыть третью ключевую тему?»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Перейти к Уроку 3"))
    kb.add(types.KeyboardButton("Вернуться к урокам"))

    await bot.send_message(message.chat.id, after_text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Перейти к Уроку 3" or m.text == "Урок 3")
async def lesson_3_intro(message):
    text = (
        "📊 Урок 3 — Задачи на избыток и недостаток\n\n"
        "«Финальный урок мини-курса!\n"
        "Разберём задачи на избыток и недостаток — один из самых частых экзаменационных форматов.\n"
        "Покажу тебе понятный алгоритм решения, который сработает в любой задаче.»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Смотреть Урок 3"))
    kb.add(types.KeyboardButton("Вернуться к урокам"))

    await bot.send_message(message.chat.id, text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Смотреть Урок 3")
async def lesson_3_video(message):
    video_url = "https://youtu.be/VIDEO3"
    await bot.send_message(message.chat.id, f"Вот видео Урока 3:\n{video_url}")

    after_text = (
        "«Ты прошёл мини-курс — и теперь понимаешь самые важные темы гораздо лучше 🎉\n"
        "Хочешь закрепить знания и подготовиться к экзамену системно?»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Узнать про курс на 1–2 месяца"))
    kb.add(types.KeyboardButton("Вернуться к началу"))

    await bot.send_message(message.chat.id, after_text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text.startswith("Узнать про курс"))
async def course_offer(message):
    text = (
        "🎓 Курс по химии 1–2 месяца\n\n"
        "«Приглашаю тебя на мой курс по химии длительностью 1–2 месяца.\n"
        "Это программа, в которой мы:\n"
        "✔ разберём все ключевые темы экзамена\n"
        "✔ будем тренироваться на заданиях разных уровней\n"
        "✔ закрепим логику решения задач и реакций\n"
        "✔ подготовимся к экзамену без стресса и хаоса\n\n"
        "🎁 Бонус для участников курса:\n"
        "получишь комплект из 6 моих работ, максимально похожих на экзаменационные.\n"
        "Этот комплект доступен только ученикам курса.»"
    )

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Посмотреть программу курса"))
    kb.add(types.KeyboardButton("Записаться на курс"))
    kb.add(types.KeyboardButton("Вернуться к урокам"))

    await bot.send_message(message.chat.id, text, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "Вернуться к урокам")
async def back_to_lessons(message):
    await bot.send_message(
        message.chat.id,
        "Выбери, куда перейти:",
        reply_markup=main_menu_keyboard()
    )


@bot.message_handler(func=lambda m: m.text == "Начать сначала" or m.text == "Вернуться к началу")
async def restart(message):
    # вызывем /start логически
    await start(message)


@bot.message_handler(func=lambda m: m.text == "Записаться" or m.text == "Записаться на курс")
async def enroll(message):
    await bot.send_message(
        message.chat.id,
        "Чтобы записаться на курс, напиши, пожалуйста, свои имя и контакт "
        "(или перейди по ссылке сайта/формы)."
    )


# На все остальные тексты – покажем меню
@bot.message_handler(content_types=["text"])
async def fallback(message):
    await bot.send_message(
        message.chat.id,
        "Я тебя не понял, выбери действие из меню ниже 🙂",
        reply_markup=main_menu_keyboard()
    )


# ---------- FASTAPI + WEBHOOK ДЛЯ RENDER ----------

@app.on_event("startup")
async def on_startup():
    """
    При старте сервиса на Render настраиваем webhook.
    Render сам подставит RENDER_EXTERNAL_URL вида:
    https://имя-сервиса.onrender.com
    """
    base_url = os.environ.get("RENDER_EXTERNAL_URL")
    if not base_url:
        print("RENDER_EXTERNAL_URL не задан, webhook не будет установлен")
        return

    webhook_url = f"{base_url}/webhook"
    await bot.set_webhook(webhook_url)
    print(f"Webhook установлен: {webhook_url}")

@app.post("/webhook")
async def telegram_webhook(request: Request):
    #Эндпоинт, куда Telegram будет слать апдейты.
    data = await request.json()
    update = types.Update.de_json(data)
    await bot.process_new_updates([update])
    return {"ok": True}

# ---------- ЗАПУСК БОТА ----------

async def main():
    print("Бот запущен локально (polling)")
    # skip_updates=True — чтобы не обрабатывать старые сообщения,
    # если бот был какое-то время оффлайн
    await bot.polling()


if __name__ == "__main__":

    asyncio.run(main())
