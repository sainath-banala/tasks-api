# Task Management REST API

A RESTful API fro managing tasks, built with Django and Django REST Framework

## What I Learned Building This

- **Django Models**: How to structure data and create database tables
- **Django Admin**: Automatic admin interface for data management
- **REST Framework**: Converting Python objects to JSON automatically
- **ViewSets**: Handling all CRUD operations with minimal code
- **Routers**: Automatic URL generation for API endpoints

## Features
- Create, read, update, delete tasks
- Mark tasks as completed/incomplete
- Automatic timestamps (created_at, updated_at)
- Admin panel for task management
- Browsable API interface

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite (Default database that comes with Django)

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/` | List all tasks |
| POST | `/api/tasks/` | Create new task |
| GET | `/api/tasks/<id>` | Get specific task |
| PUT | `/api/tasks/<id>` | Update task |
| PATCH | `/api/tasks/<id>` | Partial update |
| DELETE | `/api/tasks/<id>` | Delete task |

## Installation & Setup
```bash
# Clone repository
git clone https://github.com/sainath-banala/tasks-api.git -b main
cd tasks-api

# create virtual environment
python -m venv venv
# for windows 
source venv/Scripts/activate
# for linux
source venv/bin/activate

# install the python requirements
pip install -r requirements.txt

# Install dependencies
python manage.py migrate

# create superuser for admin
python manage.py createsuperuser

# start server
python manage.py runserver
```

### Usage Examples

**List all tasks:**
```bash
GET: http://localhost:8000/api/tasks
```

**Create a task:**
```bash
POST: http://localhost:8000/api/tasks
{
    "title": "Wakeup at 6AM",
    "description": "Wakeup 6AM daily to start the day with energy",
    "Completed": false
}
```

**Update a task:**
```bash
PUT: http://localhost:8000/api/tasks/1/
{
    "title": "Wakeup at 6AM",
    "description": "Wakeup 6AM daily to start the day with energy",
    "Completed": true
}
```

## Project Structure
```
tasks-api/
├── taskapi/          # Main project settings
├── tasks/            # Tasks app
│   ├── models.py     # Task model
│   ├── serializers.py # JSON conversion
│   ├── views.py      # API logic
│   ├── urls.py       # URL routing
│   └── admin.py      # Admin configuration
├── manage.py
└── README.md
```

## What I'm thinking to improve next
- Add user authentication (each user sees only their tasks)
- Add task categories/tags
- Add due dates and priority levels
- Add frontend

## Challenges

- **Serializer Purpose and Definition**: Wasn't clear why serializers were needed. Now understand they're the translation layer between Python objects and JSON.
- **ViewSet Magic**: Confused/shocked on, how does the queryset and serializer_class two variables are handling all the tasks of get, put, delete, post from the views.py.

## Author
Sainath Banala 
github: https://github.com/sainath-banala