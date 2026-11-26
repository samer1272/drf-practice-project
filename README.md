# Store API

A simple Django REST Framework project for managing stores.

## Features

- Create, view, update, and delete stores
- User authentication and ownership permissions
- Token authentication
- Search and ordering
- Pagination

## Run the project

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## API endpoints

- `GET /` - API overview
- `GET/POST /store/` - list or create stores
- `GET/PUT/PATCH/DELETE /store/<id>/` - manage a store
- `GET /users/` - list users
- `GET /users/<id>/` - view a user
- `POST /api/auth/token` - get an authentication token

## Search and pagination

```text
/store/?search=coffee
/store/?ordering=price
/store/?ordering=-created_at
/store/?page=2&page_size=5
```

## Run tests

```powershell
python manage.py test Store
```
