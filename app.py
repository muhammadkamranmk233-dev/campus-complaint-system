import os
import mysql.connector
from flask import Flask, render_template, request

app = Flask(__name__)
CATEGORIES = ["Classroom", "Laboratory", "Cleanliness", "IT Facility"]

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="campus_app",
        password=os.environ["DB_PASSWORD"],
        database="campus_complaints_db",
    )

@app.route("/", methods=["GET", "POST"])
def index():
    message = error = None
    if request.method == "POST":
        student_id = request.form.get("student_id", "").strip()
        category = request.form.get("category", "")
        subject = request.form.get("subject", "").strip()
        description = request.form.get("description", "").strip()

        if not (student_id and subject and description) or category not in CATEGORIES:
            error = "Please fill in all fields."
        elif len(student_id) > 100 or len(subject) > 150:
            error = "Name/ID or subject is too long."
        else:
            db = get_db()
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO complaint (student_id, category, subject, description) "
                "VALUES (%s, %s, %s, %s)",
                (student_id, category, subject, description),
            )
            db.commit()
            message = f"Complaint submitted. Your complaint ID is {cursor.lastrowid}."
            db.close()
    return render_template("index.html", categories=CATEGORIES,
                           message=message, error=error)
@app.route("/complaints")
def complaints():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT complaint_id, category, created_at, status "
        "FROM complaint ORDER BY complaint_id DESC"
    )
    rows = cursor.fetchall()
    db.close()
    return render_template("complaints.html", complaints=rows)
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )