from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

# DATABASE CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Div@4499",
    database="attendance_db"
)

# HOME
@app.route('/')
def index():
    return render_template('index.html')


# ADD ATTENDANCE (WITH DUPLICATE CHECK)
@app.route('/add', methods=['POST'])
def add():
    data = request.get_json()

    name = data['name']
    roll = data['roll']
    status = data['status']

    cursor = db.cursor(dictionary=True)

    # 🔥 CHECK DUPLICATE (same roll + same date)
    cursor.execute("SELECT * FROM students WHERE roll_no=%s AND DATE(date)=CURDATE()", (roll,))
    existing = cursor.fetchone()

    if existing:
        return jsonify({"message": "⚠️ Attendance already added today!"})

    cursor.execute(
        "INSERT INTO students (name, roll_no, status) VALUES (%s, %s, %s)",
        (name, roll, status)
    )
    db.commit()

    cursor.close()

    return jsonify({"message": "✅ Attendance Added"})


# GET DATA (LATEST FIRST)
@app.route('/get', methods=['GET'])
def get_data():
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students ORDER BY id DESC")
    data = cursor.fetchall()

    cursor.close()

    return jsonify(data)


# DELETE SINGLE RECORD
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):
    cursor = db.cursor()

    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()

    cursor.close()

    return jsonify({"message": "🗑️ Deleted"})


# UPDATE RECORD
@app.route('/update/<int:id>', methods=['PUT'])
def update(id):
    data = request.get_json()

    name = data['name']
    roll = data['roll']
    status = data['status']

    cursor = db.cursor()

    cursor.execute(
        "UPDATE students SET name=%s, roll_no=%s, status=%s WHERE id=%s",
        (name, roll, status, id)
    )
    db.commit()

    cursor.close()

    return jsonify({"message": "✏️ Updated"})


# CLEAR ALL
@app.route('/clear', methods=['GET'])
def clear():
    cursor = db.cursor()
    cursor.execute("DELETE FROM students")
    db.commit()
    cursor.close()

    return jsonify({"message": "All cleared"})


if __name__ == '__main__':
    app.run(debug=True)