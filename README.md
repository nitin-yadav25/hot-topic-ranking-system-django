# Hot Topic Ranking System (Django)

A Django-based web application that ranks and displays the top 5 trending posts based on likes.

This project demonstrates database relationships, sorting logic, admin integration, and clean UI implementation. It is built as part of an internship-level backend development assignment.

---

## Features

- Create Posts
- Category-based classification
- Like system
- Automatic Top 5 ranking by likes
- Django Admin panel integration
- Clean and modern dark UI

---

## Tech Stack

- Python 3
- Django
- SQLite
- HTML / CSS

---

## Project Structure

hot_topic_project/
│
├── posts/              # App containing models, views, and URLs  
├── templates/          # HTML Templates  
├── db.sqlite3          # Database  
├── manage.py  
└── README.md  

---

## Installation and Setup

1. Clone the repository

git clone https://github.com/nitin-yadav25/hot-topic-ranking-system-django.git
cd hot-topic-ranking-system-django


2. Create virtual environment:

python -m venv venv
venv\Scripts\activate


3. Install dependencies:
pip install django


4. Run migrations:

python manage.py migrate


5. Start the development server

python manage.py runserver


Open in browser:

http://127.0.0.1:8000/


---

## Admin Panel

Access the admin panel at:

http://127.0.0.1:8000/admin


Create categories before adding posts.

---

## Learning Outcomes

- Django Models and Relationships
- CRUD Operations
- Database Query Sorting
- Template Rendering
- Admin Panel Integration
- UI Styling

---

## Author

Nitin Yadav  
GitHub: https://github.com/nitin-yadav25
