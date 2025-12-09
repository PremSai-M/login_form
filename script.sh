# Create root
mkdir myproject && cd myproject

# Backend
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Mac/Linux)
pip install django djangorestframework django-cors-headers
django-admin startproject backend
cd backend
python manage.py startapp accounts
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

# Frontend
cd ..
npx create-react-app frontend
cd frontend
npm start
