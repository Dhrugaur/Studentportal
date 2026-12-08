import sqlite3
import pandas as pd
import os

DB_NAME = os.path.join(os.path.dirname(__file__), "students.db")

def get_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the students table if it doesn't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            course TEXT NOT NULL,
            grade TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def create_student(name, age, gender, email, course, grade):
    """Insert a new student."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        name = name.strip()
        email = email.strip().lower()
        course = course.strip()
        cursor.execute("""
            INSERT INTO students (name, age, gender, email, course, grade)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, age, gender, email, course, grade))
        conn.commit()
        new_id = cursor.lastrowid
        return True, f"Student added successfully with ID: {new_id}"
    except sqlite3.IntegrityError:
        return False, "A student with this email already exists."
    except Exception as e:
        return False, f"Error: {str(e)}"
    finally:
        conn.close()

def get_all_students(search_query=""):
    """Fetch students, optionally filtering by name or course."""
    conn = get_connection()
    if search_query:
        query = """
            SELECT * FROM students 
            WHERE name LIKE ? OR course LIKE ? OR email LIKE ?
            ORDER BY id DESC
        """
        wildcard = f"%{search_query}%"
        df = pd.read_sql_query(query, conn, params=(wildcard, wildcard, wildcard))
    else:
        query = "SELECT * FROM students ORDER BY id DESC"
        df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_student_by_id(student_id):
    """Fetch a single student record by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    return None

def update_student(student_id, name, age, gender, email, course, grade):
    """Update an existing student record."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        name = name.strip()
        email = email.strip().lower()
        course = course.strip()
        # Check if email is used by another student
        cursor.execute("SELECT id FROM students WHERE email = ? AND id != ?", (email, student_id))
        if cursor.fetchone():
            return False, "Another student is already using this email."

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, gender = ?, email = ?, course = ?, grade = ?
            WHERE id = ?
        """, (name, age, gender, email, course, grade, student_id))
        conn.commit()
        return True, "Student updated successfully."
    except Exception as e:
        return False, f"Error: {str(e)}"
    finally:
        conn.close()

def delete_student(student_id):
    """Delete a student by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        return True, "Student deleted successfully."
    except Exception as e:
        return False, f"Error: {str(e)}"
    finally:
        conn.close()
