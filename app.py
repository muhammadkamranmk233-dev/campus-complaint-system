import os
import mysql.connector
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
CATEGORIES = ["Classroom", "Laboratory", "Cleanliness", "IT Facility"]
STATUSES = ["Pending", "In Progress", "Resolved"]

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

@app.route("/search")
def search():
    complaint_id = request.args.get("id", "").strip()
    complaint = error = None
    if complaint_id:
        if not complaint_id.isdecimal():
            error = "Please enter a valid numeric ID."
        else:
            db = get_db()
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM complaint WHERE complaint_id = %s",
                (complaint_id,),
            )
            complaint = cursor.fetchone()
            db.close()
            if not complaint:
                error = "No complaint found with this ID."
    return render_template("search.html", complaint=complaint, error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM admin WHERE username = %s",
                       (request.form.get("username", "").strip(),))
        admin = cursor.fetchone()
        db.close()
        if admin and check_password_hash(admin["password_hash"],
                                         request.form.get("password", "")):
            session["admin_id"] = admin["admin_id"]
            return redirect("/admin")
        error = "Wrong username or password."
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
@app.route("/admin", methods=["GET", "POST"])
def admin_page():
    if "admin_id" not in session:
        return redirect("/login")

    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        status = request.form.get("status", "")
        if status in STATUSES:
            cursor.execute(
                "UPDATE complaint SET status = %s, updated_by = %s "
                "WHERE complaint_id = %s",
                (status, session["admin_id"], request.form.get("complaint_id")),
            )
            db.commit()
        db.close()
        return redirect("/admin")

    cursor.execute("SELECT * FROM complaint ORDER BY complaint_id DESC")
    rows = cursor.fetchall()
    db.close()
    return render_template("admin.html", complaints=rows, statuses=STATUSES)
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )