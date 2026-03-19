# app.py
from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            address TEXT,
            payment TEXT,
            items TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Serve frontend
@app.route('/')
def index():
    return render_template('index.html')

# Receive orders from frontend
@app.route('/order', methods=['POST'])
def place_order():
    data = request.get_json()
    name = data.get('name')
    address = data.get('address')
    payment = data.get('payment')
    items = ', '.join(data.get('items', []))
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO orders (name, address, payment, items, timestamp) VALUES (?, ?, ?, ?, ?)",
              (name, address, payment, items, timestamp))
    conn.commit()
    conn.close()

    # Owner notification (console)
    print(f"NEW ORDER: {name} | {items} | {payment} | {address}")

    return jsonify({"message": "Order placed successfully!"})

# Admin dashboard
@app.route('/admin')
def admin():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM orders ORDER BY id DESC")
    orders = c.fetchall()
    conn.close()
    html = "<h1>Admin Dashboard - Orders</h1><ul>"
    for o in orders:
        html += f"<li>#{o[0]} | {o[1]} | {o[4]} | {o[3]} | {o[2]} | {o[5]}</li>"
    html += "</ul>"
    return html

if __name__ == '__main__':
    app.run(debug=True)