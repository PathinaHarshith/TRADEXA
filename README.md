# Tradexa Technologies — Django Multi-Database Architecture

![Python Version](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)
![Django Version](https://img.shields.io/badge/Django-4.2+-092E20?style=flat&logo=django&logoColor=white)
![Database](https://img.shields.io/badge/Database-SQLite-003B57?style=flat&logo=sqlite&logoColor=white)

A production-quality Django web application illustrating database routing partition systems, separating operational domains (User & Post management from Product Catalog management) into two isolated physical database connections.

---

## 🏗️ Architectural Topology (ASCII Diagram)

```
             ┌──────────────────────────────────────────┐
             │            Django Web App                │
             │   (Monolithic ORM Layer & Routing)       │
             └────────────────────┬─────────────────────┘
                                  │
                                  ├─────────────────────────┐
                                  ▼ (AppRouter Middleware)  ▼
                        ┌──────────────────┐      ┌──────────────────┐
                        │    Default DB    │      │   Products DB    │
                        │  (db.sqlite3)    │      │(products.sqlite3)│
                        └────────┬─────────┘      └────────┬─────────┘
                                 │                         │
                        ┌────────┴─────────┐      ┌────────┴─────────┐
                        │ - users_app.User │      │ - products_app.  │
                        │ - users_app.Post │      │   Product        │
                        │ - Auth, Sessions │      └──────────────────┘
                        │ - Admin logs etc.│
                        └──────────────────┘
```

---

## 💾 Database Partition Strategy

The application partitions data dynamically at the routing level:

| Operational Domain | Models | Target Database | Physical File |
| :--- | :--- | :--- | :--- |
| **User & Access Management** | `User` (Custom), `Post` | `default` | `db.sqlite3` |
| **Product Inventory Catalog** | `Product` | `products_db` | `products.sqlite3` |
| **Django Framework Internals** | Auth, Sessions, ContentTypes, Admin Log | `default` | `db.sqlite3` |

---

## 🔗 The Logical Referential Integrity Conundrum (`db_constraint=False`)

To satisfy the relational constraint where `User` and `Post` are logically connected but physically separated in database constraints:
1. The `Post.user` field is declared as a `ForeignKey` referencing the custom `User` model, but configured with **`db_constraint=False`**.
2. This severs the Object-Relational Mapping (ORM) from physical database DDL engines. The SQLite engine will not execute constraint validations or native cascade deletes.
3. The routing class `AppRouter` overrides default behaviors by returning `True` in `allow_relation()`, permitting Django's query constructor to cross database schemas dynamically in python memory.

---

## 🛠️ Step-by-Step Local Setup

Follow these commands to configure the python virtual environment, install requirements, and run initial migrations:

### 1. Configure the Virtual Environment
```bash
python -m venv venv
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Linux / macOS:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Database Schemas
Generate migration files specifically mapping models inside the apps:
```bash
python manage.py makemigrations users_app
python manage.py makemigrations products_app
```

### 4. Apply Schema Migrations
```bash
# Migrate primary database (db.sqlite3)
python manage.py migrate

# Migrate secondary database (products.sqlite3)
python manage.py migrate --database=products_db
```

### 5. Create Administrative Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## 🧑‍💻 URL Reference Sheet

| URL Pattern | Destination | Access Guard | Description |
| :--- | :--- | :--- | :--- |
| `/login/` | `CustomLoginView` | Public | Sign in to user profile |
| `/register/` | `RegisterView` | Public | User profile creation form |
| `/logout/` | `CustomLogoutView` | Auth Required | End user session |
| `/posts/` | `PostListView` | Auth Required | View microblog feed |
| `/posts/create/` | `CreatePostView` | Auth Required | Compose and post new content |
| `/products/` | `ProductListView` | Public | Product catalog list |
| `/products/<id>/` | `ProductDetailView` | Public | Detail card for individual products |
| `/admin/` | Django Admin | Staff / Superuser | Centralized dashboard management |
