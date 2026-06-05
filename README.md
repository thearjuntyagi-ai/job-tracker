<h1 align="center">📋 JobTrail — Job Application Tracker</h1>

<p align="center">
  A full-stack Django web app to track every job application from <b>wishlist → applied → interview → offer</b>, with a visual pipeline dashboard and deadline reminders.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Django-5-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white" />
</p>

---

## 📸 Preview

<!-- Run the app, take a screenshot of the dashboard, save it as docs/preview.png, and it'll show here -->
<p align="center"><img src="docs/preview.png" alt="JobTrail dashboard" width="800"></p>

> _Add a dashboard screenshot here once it's running._

---

## ✨ Features

- 🔐 **User accounts** — register, log in, log out. Every user sees only their own applications.
- 📝 **Full CRUD** — add, view, edit, and delete applications.
- 📊 **Dashboard** — total / active / interview / offer counts, plus a doughnut chart of your pipeline by status.
- ⏰ **Deadline reminders** — applications due within 7 days are surfaced, and overdue ones are flagged in red.
- 🔎 **Search & filter** — find applications by company/role or filter by status.
- 🏷️ **Status & type tracking** — Wishlist, Applied, Interviewing, Offer, Rejected · Full-time, Internship, Part-time, Contract.
- 📱 **Responsive design** — works on desktop and mobile.
- 🛠️ **Admin panel** — manage all data via Django admin.

---

## 🧰 Tech Stack

| Layer | Tech |
|-------|------|
| Backend | Django 5 (class-based views) |
| Database | SQLite by default · MySQL-ready |
| Frontend | Django templates + custom CSS |
| Charts | Chart.js |
| Static files | WhiteNoise |

---

## 🚀 Getting Started

You need **Python 3.10+**.

```bash
# 1. (Recommended) create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up the database
python manage.py migrate

# 4. (Optional) load demo data to see a populated dashboard
python manage.py seed_demo      # creates user 'demo' / 'demopass123'

# 5. (Optional) create your own admin account
python manage.py createsuperuser

# 6. Run the server
python manage.py runserver
```

Open **http://127.0.0.1:8000** — register a new account, or log in with the demo user above.
Admin panel: **http://127.0.0.1:8000/admin**

---

## 🗂️ Project Structure

```
job-tracker/
├── manage.py
├── requirements.txt
├── jobtracker/              # project settings & root URLs
├── accounts/               # registration + auth wiring
├── applications/           # core app: models, views, forms, urls
│   ├── models.py           # JobApplication model
│   ├── views.py            # dashboard + CRUD (login-required, user-scoped)
│   ├── templates/applications/
│   └── management/commands/seed_demo.py
├── templates/              # base + auth templates
└── static/css/style.css    # styling
```

---

## 🐬 Switching to MySQL (optional)

1. Install the driver: `pip install mysqlclient`
2. In `jobtracker/settings.py`, comment out the SQLite `DATABASES` block and uncomment the MySQL one.
3. Set env vars (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`) or edit the defaults.
4. Run `python manage.py migrate` again.

---

## ☁️ Deployment Notes

Django needs a Python host (Vercel is best for static/Node). Good free-ish options: **Render**, **Railway**, or **PythonAnywhere**.
Before deploying, set these environment variables:

- `DJANGO_SECRET_KEY` — a long random string
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS` — your domain (e.g. `myapp.onrender.com`)
- `DJANGO_CSRF_TRUSTED_ORIGINS` — `https://myapp.onrender.com`

Static files are handled by WhiteNoise; run `python manage.py collectstatic` during the build.

---

<p align="center"><i>Built by Arjun Tyagi · the tool I use to manage my own job hunt.</i></p>
