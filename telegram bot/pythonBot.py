import telebot
import os
bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))

# 🔹 Юзернейм канала, где будет проверяться подписка
CHANNEL_ID = "@mysecondchannelB"

# Команда для публикации поста
@bot.message_handler(commands=['start'])
def send_post(message):
    markup = telebot.types.InlineKeyboardMarkup()
    btn = telebot.types.InlineKeyboardButton("Читать полностью\nDavomini o`qish", callback_data="read_more")
    markup.add(btn)

    bot.send_message(
        CHANNEL_ID,
        """QIZIQARLI FAKT
Men togam bilan magazinga bordim.
U yerda togam menga…\n\nЧтобы прочитать дальше — нажми кнопку 👇
""",
        reply_markup=markup
    )

    bot.reply_to(message, "✅ Пост с кнопкой отправлен в канал!")


# Проверка подписки и показ popup'а
@bot.callback_query_handler(func=lambda call: call.data == "read_more")
def check_subscription(call):
    try:
        # Проверяем, подписан ли пользователь
        member = bot.get_chat_member(CHANNEL_ID, call.from_user.id)
        if member.status in ['member', 'administrator', 'creator']:
            # Если подписан — показываем продолжение во всплывающем окне
            bot.answer_callback_query(
                call.id,
                "Продолжение поста:\n— U yerda tog`am menga morojeniy, snikers va alpen gold shokoladini olib berdi.",
                show_alert=True
            )
        else:
            # Если не подписан
            bot.answer_callback_query(
                call.id,
                "❌ Сначала подпишись на канал, чтобы увидеть продолжение!,\nObuna b`oling",
                show_alert=True
            )
    except Exception:
        # Если бот не может проверить (например, человек не подписан)
        bot.answer_callback_query(
            call.id,
            "❌ Сначала подпишись на канал, чтобы увидеть продолжение!,\nObuna b`oling",
            show_alert=True
        )


# Запускаем бота
bot.polling(non_stop=True)
