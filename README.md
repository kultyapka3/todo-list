# To-Do List Application

A simple and clean **To-Do List web application** built with **Django**. 
Users can register, log in, and manage their tasks — create, edit, and delete them. 
The app includes a custom template filter for correct Russian pluralization 
(e.g., "1 task", "2 tasks", "5 tasks").

### Login Page
![Login](screenshots/login_page.png)

### Main Page
![Main](screenshots/main_page.png)

### Tasks Addition Form
![Form](screenshots/form_page.png)

---

## Features

- User registration and login (without email confirmation).
- Create, edit, and delete tasks.
- Mark tasks as complete/incomplete.
- Responsive and user-friendly interface.
- Custom Django template filter for Russian pluralization.
- Data stored in SQLite (can be extended to PostgreSQL / MySQL).

---

## Technologies Used

- Python
- Django
- SQLite (default database)
- HTML / CSS
- Custom Template Tags – For Russian language support

---

## Project Structure

```
todo_list
    ├───todo_list    # Project settings and config
    │   ├───__init__.py
    │   ├───asgi.py
    │   ├───settings.py
    │   ├───urls.py
    │   └───wsgi.py
    ├───base    # Main app
    │   ├───migrations
    │   │   └───__init__.py
    │   ├───templates
    │   │   └───base
    │   │       ├───main.html
    │   │       ├───login.html
    │   │       ├───register.html
    │   │       ├───task.html
    │   │       ├───task_confirm_delete.html
    │   │       ├───task_form.html
    │   │       └───task_list.html
    │   ├───templatetags    # Custom filter for Russian pluralization
    │   │   ├───__init__.py
    │   │   └───pluralize_ru.py
    │   ├───__init__.py
    │   ├───admin.py
    │   ├───apps.py
    │   ├───models.py
    │   ├───tests.py
    │   ├───urls.py
    │   └───views.py
    ├───db.sqlite3    # SQLite database
    └───manage.py    # Django management script
```

---

## How to Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/your-repo-name.git 
   cd your-repo-name
   
2. Create and activate a virtual environment:

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   
3. Install dependencies:

    ```bash
    pip install -r requirements.txt
   
4. Apply migrations:

    ```bash
    python manage.py makemigrations
    python manage.py migrate
   
5. Run the development server:

    ```bash
    python manage.py runserver
   
6. Open your browser and go to: http://127.0.0.1:8000/

---

## Admin Panel

To access the admin panel:

1. Create a superuser:

    ```bash
    python manage.py createsuperuser
   
2. Go to: http://127.0.0.1:8000/admin

---

## Custom Russian Pluralization Filter

The app uses a custom template filter pluralize_ru to correctly display Russian words based on number.

Example:

```
{{ count }} incomplete task{{ count|pluralize_ru:',s,' }}
```

But for Russian:

```
{% load pluralize_ru %}
У тебя {{ count }} невыполненн{{ count|pluralize_ru:'ая,ые,ых' }} задач{{ count|pluralize_ru:'а,и,' }}.
```

---

## Testing

You can test the functionality of adding, editing, and deleting tasks through the Main page or the admin panel.
