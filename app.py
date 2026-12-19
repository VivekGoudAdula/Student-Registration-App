 
from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Temporary in-memory storage
students = []


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# EXPERIMENT 1: STUDENT REGISTRATION
@app.route("/students", methods=["GET", "POST"])
def student_registration():

    message = None

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        student_id = request.form.get("student_id", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()

        if not all([name, student_id, email, course]):
            message = "Please fill in all the required fields."

        elif any(s["student_id"] == student_id for s in students):
            message = "This student ID is already registered."

        else:
            student = {
                "student_id": student_id,
                "name": name,
                "email": email,
                "course": course
            }

            students.append(student)
            message = "Student registered successfully!"

    return render_template(
        "student.html",
        message=message,
        students=students
    )


# EXPERIMENT 2: CLOUD CALCULATOR
@app.route("/calculator", methods=["GET", "POST"])
def calculator():

    result = None
    error = None

    if request.method == "POST":

        try:
            num1 = float(request.form.get("num1", ""))
            num2 = float(request.form.get("num2", ""))
            operation = request.form.get("operation")

            if operation == "add":
                result = num1 + num2

            elif operation == "subtract":
                result = num1 - num2

            elif operation == "multiply":
                result = num1 * num2

            elif operation == "divide":
                if num2 == 0:
                    error = "Division by zero is not allowed."
                else:
                    result = num1 / num2

            else:
                error = "Invalid mathematical operation."

        except (ValueError, TypeError):
            error = "Please enter valid numerical values."

    return render_template(
        "calculator.html",
        result=result,
        error=error
    )


# EXPERIMENT 3: PYTHON FLASK APPLICATION
@app.route("/flask-demo")
def flask_demo():

    return render_template("flask_demo.html")


@app.route("/about")
def about():

    return jsonify({
        "application": "Cloud Lab 9 Flask Application",
        "framework": "Python Flask",
        "purpose": "Demonstrating cloud application deployment",
        "status": "Running"
    })


@app.route("/health")
def health():

    return jsonify({
        "status": "healthy",
        "message": "Flask application is running successfully"
    }), 200


# EXPERIMENT 4: REST API
@app.route("/api/students", methods=["GET", "POST"])
def student_api():

    # GET: Retrieve student records
    if request.method == "GET":

        return jsonify({
            "status": "success",
            "total_students": len(students),
            "students": students
        }), 200

    # POST: Add a new student
    if request.method == "POST":

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "A valid JSON object is required."
            }), 400

        student_id = str(data.get("student_id", "")).strip()
        name = str(data.get("name", "")).strip()
        course = str(data.get("course", "")).strip()

        if not all([student_id, name, course]):
            return jsonify({
                "status": "error",
                "message": "Student ID, name and course are required."
            }), 400

        if any(s["student_id"] == student_id for s in students):
            return jsonify({
                "status": "error",
                "message": "Student ID already exists."
            }), 409

        student = {
            "student_id": student_id,
            "name": name,
            "course": course
        }

        students.append(student)

        return jsonify({
            "status": "success",
            "message": "Student added successfully.",
            "student": student
        }), 201


# REST API TESTING PAGE
@app.route("/api-demo")
def api_demo():

    return render_template("api_demo.html")

# APPLICATION ENTRY POINT
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
