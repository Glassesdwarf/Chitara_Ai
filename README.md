# Citara AI Music Generator – Domain Layer (Exercise 3)

## 📌 Overview
This project implements the **domain layer** of the Citara AI Music Generator system using Django ORM.

The focus is on:
- Domain modeling
- Data persistence
- Relationships between entities
- Basic CRUD operations

This project does NOT include UI, authentication, or AI functionality, as per exercise requirements.

---

## 🧠 Domain Model

The system includes the following core entities:

- **User**: Represents a user who generates music
- **MusicGenerationRequest**: A request to generate music
- **MusicTrack**: The generated music output
- **ShareLink**: A link used to share a music track

### Relationships

- User → MusicGenerationRequest (1:M)
- MusicGenerationRequest → MusicTrack (1:1)
- MusicTrack → ShareLink (1:M)

---

## ⚙️ Technologies Used

- Python 3.x
- Django
- SQLite (default database)

---

## 🚀 Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/Glassesdwarf/Chitara_Ai
cd Chitara_Ai

2. Install dependencies:

```bash
pip install django

3.Apply Migration

```bash
python manage.py makemigrations
python manage.py migrate

4.Create superuser:

```bash
python manage.py createsuperuser

5.Run the server:

```bash
python manage.py runserver

## Access the Application
Open your browser and go to:

```bash
http://127.0.0.1:8000/admin

Login using your superuser account.

## CRUD Functionality
CRUD operations are implemented using Django Admin:

Create: Add new users, requests, tracks, and share links
Read: View stored data
Update: Modify existing records
Delete: Remove records

All operations persist data in the database.

## Project Structure
Chitara_Ai/
│
├── manage.py
├── citara_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── music/
│   ├── models.py
│   ├── admin.py
│   ├── migrations/
│
└── README.md

