# Telegram Bot with PostgreSQL

This project is a **Telegram bot** that includes **German language tests** for **A1 and A2 levels**.  
It uses **PostgreSQL** as the database to store and manage questions, answers, and user data.

---

## 🚀 Features
- German language test for A1 and A2 levels  
- Admin section to add and manage questions  
- Data stored securely in PostgreSQL  
- Simple `.env` configuration  

---

## ⚙️ Installation and Run

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
```

### 2. Create a database  
Make sure you have PostgreSQL installed and create a database for the bot.

### 3. Create a `.env` file  
Inside the project directory, create a `.env` file and set the following values:

```
BOT_TOKEN=your_telegram_bot_token
DATABASE_URL=your_postgresql_database_url
```

### 4. Install dependencies  
Install the required Python packages using pip:

```bash
pip install -r requirements.txt
```

### 5. Run the bot  
Start the bot with:

```bash
python bot.py
```

---

## 👑 Admin Access
If you want the bot to display the **question-adding section** for admins,  
you must enter your **Telegram user ID** in the `admins` list inside `bot.py`.

Example:
```python
admins = [123456789]
```

---

## 📂 Project Structure
```
.
├── bot.py
├── database/
├── requirements.txt
├── .env
└── README.md
```
