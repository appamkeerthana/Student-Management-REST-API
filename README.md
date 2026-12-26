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
| GET | `/students` | View all students |
| GET | `/students/{id}` | View a student by ID |
| POST | `/students` | Add a student |
| PUT | `/students/{id}` | Update student details |
| DELETE | `/students/{id}` | Delete student records |

## Project Structure

```text
Student_Management_API/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── students.db
```

## Installation

1. Clone the repository.

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:

   ```bash
   python app.py
   ```

4. Open your browser:

   ```text
   http://127.0.0.1:5000
   ```

## API Testing

All five major API operations were tested successfully using Postman.

- GET – Retrieve student records
- POST – Add new students
- PUT – Update existing student details
- DELETE – Remove student records

## Developer

**Keerthana Appam**

B.Tech Computer Science Engineering | AI & ML