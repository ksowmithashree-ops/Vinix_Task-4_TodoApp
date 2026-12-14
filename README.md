# To-Do List Web App

A responsive To-Do List built with **Python (Flask)** and **SQLite**.

## Features
- Add, edit, complete, delete tasks
- Filter: All / Active / Completed
- Clear completed tasks
- Data stored in an SQLite database (`todo.db`)
- Responsive dark UI (works on mobile and desktop)

## Run
```
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Structure
- `app.py` - routes and database logic
- `templates/index.html` - UI (Jinja template)
- `static/style.css` - styling
