from flask import Flask, render_template, request, redirect
import mysql.connector
import os
from urllib.parse import urlparse

app = Flask(__name__)

# 🔥 Function to connect DB
def get_db_connection():
    db_url = os.getenv("mysql://root:fdMczUvMdpvMDLVWiYjotufDCTnulRyo@interchange.proxy.rlwy.net:58211/railway")

    # 👉 fallback (important)
    if not db_url:
        db_url = "mysql://root:fdMczUvMdpvMDLVWiYjotufDCTnulRyo@interchange.proxy.rlwy.net:58211/railway"

    url = urlparse(db_url)

    db = mysql.connector.connect(
        host=url.hostname,
        user=url.username,
        password=url.password,
        database=url.path[1:],   # remove "/"
        port=url.port
    )

    return db


# Home - Display Data
@app.route('/')
def index():
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM customer")
        data = cursor.fetchall()
        db.close()
        return render_template('index.html', customers=data)
    except Exception as e:
        return f"Error: {e}"


# Add Data
@app.route('/add', methods=['POST'])
def add():
    try:
        db = get_db_connection()
        cursor = db.cursor()

        name = request.form['name']
        mobile = request.form['mobile']
        amount = request.form['amount']
        location = request.form['location']

        cursor.execute(
            "INSERT INTO customer (name, mobile, amount, location) VALUES (%s,%s,%s,%s)",
            (name, mobile, amount, location)
        )

        db.commit()
        db.close()
        return redirect('/')
    except Exception as e:
        return f"Error: {e}"


# Delete Data
@app.route('/delete/<mobile>')
def delete(mobile):
    try:
        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute("DELETE FROM customer WHERE mobile=%s", (mobile,))
        db.commit()
        db.close()
        return redirect('/')
    except Exception as e:
        return f"Error: {e}"


# Update Data
@app.route('/update', methods=['POST'])
def update():
    try:
        db = get_db_connection()
        cursor = db.cursor()

        name = request.form['name']
        mobile = request.form['mobile']
        amount = request.form['amount']
        location = request.form['location']

        cursor.execute("""
            UPDATE customer 
            SET name=%s, amount=%s, location=%s 
            WHERE mobile=%s
        """, (name, amount, location, mobile))

        db.commit()
        db.close()
        return redirect('/')
    except Exception as e:
        return f"Error: {e}"


if __name__ == '__main__':
    app.run(debug=True)