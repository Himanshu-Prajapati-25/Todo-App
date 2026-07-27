# 📝 Todo App (Django)

> ⚠️ **Disclaimer:** Ye project **sirf practice aur learning purpose** ke liye banaya gaya hai. Ye production-ready application nahi hai aur real-world/commercial use ke liye recommend nahi kiya jaata.

## 📌 About

Ek simple Todo application jo **Django Framework** ka use karke banaya gaya hai. Isme user apne tasks add, update, complete aur delete kar sakta hai.

## 🛠️ Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite (local development) / PostgreSQL (production, Vercel)
- **Deployment:** Vercel

## ✨ Features

- Task add karna
- Task ko complete/incomplete mark karna
- Task delete karna
- Task list view karna

## 🚀 Local Setup

```bash
# Repo clone karo
git clone <your-repo-url>
cd <project-folder>

# Virtual environment banao aur activate karo
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Dependencies install karo
pip install -r requirements.txt

# Migrations run karo
python manage.py migrate

# Server start karo
python manage.py runserver
```

App `http://127.0.0.1:8000/` par chalega.

## ☁️ Deployment (Vercel)

1. `requirements.txt` update rakho aur `settings.py` mein `SECRET_KEY`, `DEBUG` ko environment variables se load karo.
2. `ALLOWED_HOSTS` mein `.vercel.app` add karo.
3. `STATIC_ROOT` set karo — Vercel deploy ke time `collectstatic` automatically chal jaata hai.
4. SQLite serverless environment mein persist nahi hota, isliye production DB ke liye free **PostgreSQL** (Neon/Supabase) use karo aur `DATABASE_URL` env variable se connect karo.
5. Code GitHub par push karke Vercel dashboard se project import karo (`Add New > Project`).
6. Vercel project settings mein environment variables (`SECRET_KEY`, `DEBUG=False`, `DATABASE_URL`) add karo.
7. Deploy karo, phir `vercel pull` se env vars local laake `python manage.py migrate` remote DB par run karo.

## 📂 Project Structure

```
todo_app/
├── manage.py
├── requirements.txt
├── <project_name>/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── <app_name>/
    ├── models.py
    ├── views.py
    ├── urls.py
    └── templates/
```

## 🙋 Note

Ye repository ek **learning/practice project** hai, jo Django aur deployment workflows samajhne ke liye banaya gaya hai. Feedback aur suggestions welcome hain!
