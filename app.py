from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
import re

app = Flask(__name__)

DATABASE = "students.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)

    count = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]

    if count == 0:
        conn.executemany(
            "INSERT INTO students (name, course, year) VALUES (?, ?, ?)",
            [
                ("Keerthana", "CSE", 2),
                ("Rahul", "IT", 2)
            ]
        )

    conn.commit()
    conn.close()


def valid_course(course):
    return bool(re.fullmatch(r"[A-Za-z][A-Za-z &.-]*", course))


def valid_year(year):
    try:
        year = int(year)
        return year if 1 <= year <= 4 else None
    except (ValueError, TypeError):
        return None


def get_all_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return students


@app.route('/')
def home():
    students = get_all_students()
    return render_template('index.html', students=students)


@app.route('/add-student', methods=['POST'])
def add_student():
    name = request.form.get('name', '').strip()
    course = request.form.get('course', '').strip()
    year = valid_year(request.form.get('year'))

    if not name or not course or year is None:
        return "Please enter valid student details", 400

    if not valid_course(course):
        return "Course must contain letters only", 400

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (name, course, year) VALUES (?, ?, ?)",
        (name, course, year)
    )
    conn.commit()
    conn.close()

    return redirect(url_for('home'))


@app.route('/update-student/<int:student_id>', methods=['POST'])
def update_student(student_id):
    name = request.form.get('name', '').strip()
    course = request.form.get('course', '').strip()
    year = valid_year(request.form.get('year'))

    if not name or not course or year is None:
        return "Please enter valid student details", 400

    if not valid_course(course):
        return "Course must contain letters only", 400

    conn = get_db_connection()
    result = conn.execute(
        "UPDATE students SET name = ?, course = ?, year = ? WHERE id = ?",
        (name, course, year, student_id)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return "Student not found", 404

    return redirect(url_for('home'))


@app.route('/delete-student/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    conn = get_db_connection()
    result = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return "Student not found", 404

    return redirect(url_for('home'))


@app.route('/students', methods=['GET'])
def get_students():
    students = get_all_students()
    return jsonify([dict(student) for student in students])


@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    name = str(data.get('name', '')).strip()
    course = str(data.get('course', '')).strip()
    year = valid_year(data.get('year'))

    if not name or not course or year is None:
        return jsonify({"error": "Please enter valid student details"}), 400

    if not valid_course(course):
        return jsonify({"error": "Course must contain letters only"}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO students (name, course, year) VALUES (?, ?, ?)",
        (name, course, year)
    )
    student_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student added successfully",
        "student": {
            "id": student_id,
            "name": name,
            "course": course,
            "year": year
        }
    }), 201


@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    conn.close()

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(student))


@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student_api(student_id):
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    conn = get_db_connection()

    existing = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if existing is None:
        conn.close()
        return jsonify({"error": "Student not found"}), 404

    name = str(data.get('name', existing['name'])).strip()
    course = str(data.get('course', existing['course'])).strip()
    year = valid_year(data.get('year', existing['year']))

    if not name or not course or year is None:
        conn.close()
        return jsonify({"error": "Please enter valid student details"}), 400

    if not valid_course(course):
        conn.close()
        return jsonify({"error": "Course must contain letters only"}), 400

    conn.execute(
        "UPDATE students SET name = ?, course = ?, year = ? WHERE id = ?",
        (name, course, year, student_id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student updated successfully",
        "student": {
            "id": student_id,
            "name": name,
            "course": course,
            "year": year
        }
    })


@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student_api(student_id):
    conn = get_db_connection()

    result = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"})


if __name__ == '__main__':
    initialize_database()
    app.run(debug=True)