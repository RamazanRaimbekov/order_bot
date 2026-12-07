from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext, ConversationHandler, \
    CallbackQueryHandler

TOKEN = "8839722842:AAEEWvsocp8uRadoBdnjv15JoAgBtB-Bxgc"

user_cart = {}
user_address = {}
user_language = {}
waiting_for_address = {}

TEXTS = {
    "start": {
        "uz": "Quyidagilardan birini tanlang:",
        "ru": "Выберите одно из следующего:",
        "en": "Please select one of the following:"
    },
    "settings_language": {
        "uz": "Tilni tanlang:",
        "ru": "Выберите язык:",
        "en": "Choose a language:"
    },
    "order_empty": {
        "uz": "Siz hech narsa buyurtma bermagansiz 🤷‍♂️",
        "ru": "Вы ещё ничего не заказали 🤷‍♂️",
        "en": "You haven't ordered anything 🤷‍♂️"
    },
    "address_saved": {
        "uz": "✅ Manzilingiz saqlandi: {}",
        "ru": "✅ Ваш адрес сохранен: {}",
        "en": "✅ Your address has been saved: {}"
    },
    "feedback_received": {
        "uz": "✅ Qabul qilindi, rahmat! 😊",
        "ru": "✅ Получено, спасибо! 😊",
        "en": "✅ Received, thank you! 😊"
    }
}

MENU_BUTTONS = {
    "uz": ["🍴 Menyu", "🛍 Mening buyurtmalarim", "📍 Manzilni sozlash", "✍️ Fikir bildirish", "⚙️ Sozlamalar"],
    "ru": ["🍴 Меню", "🛍 Мои заказы", "📍 Настроить адрес", "✍️ Оставить отзыв", "⚙️ Настройки"],
    "en": ["🍴 Menu", "🛍 My Orders", "📍 Set Address", "✍️ Feedback", "⚙️ Settings"]
}

LANG_BUTTONS = {
    "uz": [("🇺🇿 O'zbekcha", "lang_uz"), ("🇷🇺 Русский", "lang_ru"), ("🇬🇧 English", "lang_en")],
    "ru": [("🇺🇿 Узбекский", "lang_uz"), ("🇷🇺 Русский", "lang_ru"), ("🇬🇧 Английский", "lang_en")],
    "en": [("🇺🇿 Uzbek", "lang_uz"), ("🇷🇺 Russian", "lang_ru"), ("🇬🇧 English", "lang_en")]
}


def get_text(chat_id, key):
    lang = user_language.get(chat_id, "uz")
    return TEXTS[key][lang]


def start(update: Update, context: CallbackContext):
    chat_id = update.message.chat.id
    lang = user_language.get(chat_id, "uz")

    buttons = MENU_BUTTONS[lang]
    keyboard = [
        [KeyboardButton(buttons[0])],
        [KeyboardButton(buttons[1]), KeyboardButton(buttons[2])],
        [KeyboardButton(buttons[3]), KeyboardButton(buttons[4])],
    ]

    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    update.message.reply_text(get_text(chat_id, "start"), reply_markup=reply_markup)


def show_language_keyboard(chat_id):
    buttons = LANG_BUTTONS.get(user_language.get(chat_id, "uz"))
    keyboard = [[InlineKeyboardButton(text, callback_data=data)] for text, data in buttons]
    return InlineKeyboardMarkup(keyboard)


def handle_message(update: Update, context: CallbackContext):
    text = update.message.text
    chat_id = update.message.chat.id

    lang = user_language.get(chat_id, "uz")
    buttons = MENU_BUTTONS[lang]

    if text == buttons[0]:
        keyboard = [
            [KeyboardButton("Burgerlar 🍔"), KeyboardButton("Pizza 🍕")],
            [KeyboardButton("Taco 🌮"), KeyboardButton("Lavash 🌯")],
            [KeyboardButton("⬅️ Orqaga")],
        ]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        update.message.reply_text("O'zingizga yoqgan bo'limni tanlang: ", reply_markup=reply_markup)

# ...




    elif text == "⬅️ Orqaga":
        start(update, context)


    elif text == buttons[1]:
        cart = user_cart.get(chat_id, [])
        if not cart:
            update.message.reply_text(get_text(chat_id, 'order_empty'))
        else:
            msg = "Singiz savatingiz:\n\n"
            total = 0
            for item in cart:
                total += item['price'] * item['qty']
                msg += f"{item['name']} x{item['qty']} = {item['price'] * item['qty']} so'm\n"
            msg += f"\nJami: {total} so'm"
            update.message.reply_text(msg)


    elif text == buttons[4]:
        reply_markup = show_language_keyboard(chat_id)
        update.message.reply_text(get_text(chat_id, "settings_language"), reply_markup=reply_markup)

    elif text == "Burgerlar 🍔":
        show_burger(update, context)

    elif text == "Pizza 🍕":
        show_pizza(update, context)

    elif text == "Taco 🌮":
        show_taco(update, context)

    elif text == "Lavash 🌯":
        show_lavash(update, context)


def show_burger(update: Update, context: CallbackContext):
    keyboard = [
        [
            InlineKeyboardButton("1", callback_data="qty_1"),
            InlineKeyboardButton("2", callback_data="qty_2"),
            InlineKeyboardButton("3", callback_data="qty_3"),
            InlineKeyboardButton("4", callback_data="qty_4"),
            InlineKeyboardButton("5", callback_data="qty_5"),
        ],
        [InlineKeyboardButton("Savatga qo'shish 🛒", callback_data="add_Burger")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    with open("burger.jpg", 'rb') as photo:
        update.message.reply_photo(
            photo=photo,
            caption="<b>🍔 Chiz Burger</b>\n\n"
                    "Yumshoq va dumaloq bulochkadagi xushboy "
                    "Grill sousi ostida mol go'shtidan shirali kotlet, 'Chedder' pishlog'i bo'lagi,"
                    "yangi yetilib pishgan pomidor va marinadlangan bodringning dumaloq bo'lakchalari, "
                    "qizil piyoz halqasi, 'Aysberg' salati bargi.\n\n"
                    "<b>Narxi: 60.000 so'm</b>",
            reply_markup=reply_markup,
            parse_mode="HTML",
        )



def show_pizza(update: Update, context: CallbackContext):
    keyboard = [
        [
            InlineKeyboardButton("1", callback_data="qty_1"),
            InlineKeyboardButton("2", callback_data="qty_2"),
            InlineKeyboardButton("3", callback_data="qty_3"),
            InlineKeyboardButton("4", callback_data="qty_4"),
            InlineKeyboardButton("5", callback_data="qty_5"),
        ],
        [InlineKeyboardButton("Savatga qo'shish 🛒", callback_data="add_Pizza")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)


    with open("pizza.jpg", 'rb') as photo:
        update.message.reply_photo(
            photo=photo,
            caption="<b>🍕 Pizza</b>\n\n"
                    "Yupqa va yumshoq xamir ustiga maxsus pomidor sousi surtilib, mo'l miqdorda eritilgan "
                    "Mozzarella pishlog'i, shirali go'sht, yangi pomidor, zaytun, bulg'or qalampiri va "
                    "xushbo'y ziravorlar bilan tayyorlangan  mazali pizza. Har bir bo'lagi betakror ta'm "
                    "va yoqimli hidni hadya etadi.\n\n"
                    "<b>Narxi: 70.000 so'm</b>",
            reply_markup = reply_markup,
            parse_mode = "HTML",
        )


def show_taco(update: Update, context: CallbackContext):
    keyboard = [
        [
            InlineKeyboardButton("1", callback_data="qty_1"),
            InlineKeyboardButton("2", callback_data="qty_2"),
            InlineKeyboardButton("3", callback_data="qty_3"),
            InlineKeyboardButton("4", callback_data="qty_4"),
            InlineKeyboardButton("5", callback_data="qty_5"),
        ],
        [InlineKeyboardButton("Savatga qo'shish 🛒", callback_data="add_Taco")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)



    with open("taco.jpg", 'rb') as photo:
        update.message.reply_photo(
            photo=photo,
            caption="<b>Taco 🌮</b>\n\n"
                    "Yumshoq yoki qarsildoq tortilla ichiga shirali go'sht, "
                    "yangi pomidor, maydalangan Cheddar pishlog'i, qarsildoq "
                    "salat barglari, qizil piyoz va maxsus sous qo'shilib tayyorlangan "
                    "mazali taco. Har bir luqmasida yangi masalliqlar va ziravorlarning "
                    "betakror uyg'unligi mujassam..\n\n"
                    "<b>Narxi: 50.000 so'm</b>",
            reply_markup = reply_markup,
            parse_mode = "HTML",
        )

def show_lavash(update: Update, context: CallbackContext):
    keyboard = [
        [
            InlineKeyboardButton("1", callback_data="qty_1"),
            InlineKeyboardButton("2", callback_data="qty_2"),
            InlineKeyboardButton("3", callback_data="qty_3"),
            InlineKeyboardButton("4", callback_data="qty_4"),
            InlineKeyboardButton("5", callback_data="qty_5"),
        ],
        [InlineKeyboardButton("Savatga qo'shish 🛒", callback_data="add_Lavash")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    with open("lavash.jpg", 'rb') as photo:
        update.message.reply_photo(
            photo=photo,
            caption="<b>Lavash 🌯</b>\n\n"
                    "Yumshoq lavash noniga shirali mol yoki tovuq go'shti, "
                    "yangi pomidor, bodring, qarsildoq karam, kartoshka fri, "
                    "eritilgan pishloq va maxsus souslar qo'shilib o'ralgan mazali "
                    "taom. To'yimli, xushbo'y va har bir luqmasi betakror ta'm "
                    "baxsh etadi...\n\n"
                    "<b>Narxi: 45.000 so'm</b>",
            reply_markup = reply_markup,
            parse_mode = "HTML",
        )


def button_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    chat_id = query.message.chat.id
    data = query.data
    query.answer()

    if data.startswith("lang_"):
        lang = data.split("_")[1]
        user_language[chat_id] = lang
        query.message.reply_text(f"Til o'zgardi, qayta /start bosing!")

    elif data.startswith("qty_"):
        qty = int(data.split("_")[1])
        context.user_data["selected_qty"] = qty
        query.message.reply_text(f"{qty} dona tanlandi ✅")

    elif data.startswith("add_"):
        product_key = data.split("_")[1]
        qty = context.user_data.get("selected_qty", 1)

        products = {
            "Burger": {"name": "🍔 Chiz Burger", "price": 60000},
            "Pizza": {"name": "🍕 Pizza", "price": 70000},
            "Taco": {"name": "🌮 Taco", "price": 50000},
            "Lavash":{"name": "🌯 Lavash", "price": 45000},
        }


        product = products.get(product_key)
        if product:
            card = user_cart.get(chat_id, [])
            card.append({"name": product['name'], "price": product["price"], "qty": qty})
            user_cart[chat_id] = card

            total_items = sum(item["qty"] for item in card)

            keyboard = [
                [InlineKeyboardButton(f"Savani ko'rish ({total_items})", callback_data="view_card")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            query.message.reply_text(
                f"{product['name']} x{qty} savatga qo'shildi",
                reply_markup=reply_markup
            )
        else:
            query.message.reply_text("Mahsulomat toplimadi !")


    elif data == "view_card":
        cart = user_cart.get(chat_id, [])
        if not cart:
            query.message.reply_text(get_text(chat_id, "order_empty"))
        else:
            msg = "🛒 Sizning savatingiz:\n\n"
            total = 0
            for item in cart:
                subtotal = item["price"] * item["qty"]
                total += subtotal
                msg += f"{item['name']} x{item['qty']} = {subtotal} so'm\n"
            msg += f"\n💰 Jami: {total} so'm"
            query.message.reply_text(msg)


def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    dp.add_handler(CallbackQueryHandler(button_callback))

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
