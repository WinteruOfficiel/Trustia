# Trustia Django Project

A simple Django project for managing invoices and products.

## Project Structure

- `ex2/` - Main Django project folder
  - `manage.py` - Django management script
  - `requirements.txt` - Python dependencies
  - `db.sqlite3` - Mock database (SQLite)
  - `config/` - Django settings and configuration
  - `invoices/` - Invoices app (models, views, templates)
  - `products/` - Products app (models, views, templates)
- `ex1.py` - (Exercise 1)

## Quickstart

1. **Clone the repository**


2. **Prepare Python virtual environment**

```bash
cd ex2
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Environment variables**

Copy `.env.example` to `.env` and adjust as needed:

```bash
cp .env.example .env
```

5. **Apply migrations**

```bash
python manage.py migrate
```

6. **(Optional) Populate mock database**

```bash
python manage.py populate_products
```

7. **Run the development server**

```bash
python manage.py runserver
```

The app will be available at http://127.0.0.1:8000/

---

