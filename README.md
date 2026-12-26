# Student Management REST API

A Student Management System developed using Python Flask and SQLite. It provides an interactive web interface and REST API endpoints to manage student records.

## Features

- Add new student records
- View all students
- Search students by ID
- Update student details
- Delete student records
- SQLite database for permanent storage
- Input validation
- Interactive web interface
- REST API integration

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Postman

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /students | View all students |
| GET | /students/<id> | View a student by ID |
| POST | /students | Add a student |
| PUT | /students/<id> | Update student details |
| DELETE | /students/<id> | Delete a student |

## Project Structure

Student_Management_API/

- app.py
- students.db
- templates/
  - index.html
- static/
  - style.css
- requirements.txt
- README.md
- .gitignore

## Installation

1. Clone the repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the application:

   python app.py

4. Open your browser:

   http://127.0.0.1:5000

## API Testing

All five major API operations were tested successfully using Postman.

## Developer

Keerthana Appam

B.Tech Computer Science Engineering | AI & ML