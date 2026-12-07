# 🍔 Food Ordering Telegram Bot

\<p align="center">   \<b>A Simple & Interactive Food Ordering Bot Built with Python\</b> \</p>

\<p align="center">   🇺🇿 Uzbek | 🇷🇺 Russian | 🇬🇧 English \</p>

---

## 📌 About The Project

**Food Ordering Telegram Bot** is a Python-based Telegram bot that allows users to browse food products, select quantities, add items to their shopping cart, and calculate the total order price.

The project provides a simple and user-friendly ordering experience directly inside Telegram.

## ✨ Features

- 🌍 **Multilingual Support**
  - Uzbek
  - Russian
  - English
- 🍔 **Food Categories**
  - Burger
  - Pizza
  - Taco
  - Lavash
- 🖼️ Product images and descriptions
- 🔢 Select product quantities (1–5)
- 🛒 Add products to shopping cart
- 📋 View shopping cart
- 💰 Automatic total price calculation
- ⌨️ Interactive Telegram keyboards
- 🔄 Callback query handling
- ⚡ Fast and simple interaction

## 🛠️ Technologies Used

| Technology          | Description                  |
| ------------------- | ---------------------------- |
| Python              | Main programming language    |
| python-telegram-bot | Telegram Bot API integration |
| Telegram Bot API    | Communication with Telegram  |
| Git                 | Version control              |
| GitHub              | Source code hosting          |

## 📂 Project Structure

```text
order-bot/
│
├── main.py          # Main bot application
│
├── burger.jpg       # Burger product image
├── pizza.jpg        # Pizza product image
├── taco.jpg         # Taco product image
├── lavash.jpg       # Lavash product image
│
├── requirements.txt # Python dependencies
├── README.md        # Project documentation
└── .gitignore       # Git ignored files
```

## 🍽️ Available Products

| Product        |      Price |
| -------------- | ---------: |
| 🍔 Chiz Burger | 60,000 UZS |
| 🍕 Pizza       | 70,000 UZS |
| 🌮 Taco        | 50,000 UZS |
| 🌯 Lavash      | 45,000 UZS |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/order-bot.git
```

### 2. Navigate to the project directory

```bash
cd order-bot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install required libraries

Install all project dependencies using:

```bash
pip install -r requirements.txt
```

Alternatively, install the required library manually:

```bash
pip install python-telegram-bot==13.15
```

### 6. Configure Telegram Bot Token

1. Open Telegram.
2. Find [@BotFather](https://t.me/BotFather).
3. Create a new bot using `/newbot`.
4. Get your bot token.
5. Configure the token securely in your project.

### 7. Run the bot

```bash
python main.py
```

## 📦 Requirements

Create a `requirements.txt` file:

```text
python-telegram-bot==13.15
```

**Python:** Compatible with Python 3.7–3.9 for this legacy dependency version.

## 🛒 How to Use

1. Start the bot with `/start`.
2. Choose your preferred language.
3. Open the food menu.
4. Select a food category.
5. Choose the quantity.
6. Add the product to your cart.
7. View your cart.
8. Check the total order price.

## 🧠 What I Learned

Through this project, I practiced:

- Python functions and dictionaries
- Conditional statements and loops
- Telegram Bot API integration
- CommandHandler and MessageHandler
- CallbackQueryHandler
- InlineKeyboardMarkup
- ReplyKeyboardMarkup
- User-specific data management
- Shopping cart implementation
- Multilingual bot development


## 👨‍💻 Author

**Ramazan Raimbekov**

*Python Backend Developer*

**Technologies & Skills:**

Python • Django • FastAPI • Aiogram • REST API • SQLite • Git • GitHub

---

\<p align="center">
&#x20; ⭐ If you like this project, don't forget to give it a star!
\</p>

\<p align="center">
&#x20; Made with ❤️ and Python
\</p>
