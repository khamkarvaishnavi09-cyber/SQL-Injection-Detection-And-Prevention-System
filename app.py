from flask import Flask, render_template, request, redirect, session, flash
import sqlite3
import os
import datetime

app = Flask(__name__)
app.secret_key = "secret123"


# ---------------- FILES ----------------
LOG_FILE = "log.txt"
BLOCK_FILE = "blocked.txt"

if not os.path.exists(LOG_FILE):
    open(LOG_FILE, "w").close()

if not os.path.exists(BLOCK_FILE):
    open(BLOCK_FILE, "w").close()


# ---------------- BLOCK SYSTEM ----------------
def is_blocked(user):
    with open(BLOCK_FILE) as f:
        return user in f.read().splitlines()


def block_user(user):
    with open(BLOCK_FILE, "a") as f:
        f.write(user + "\n")


# ---------------- ATTACK COUNTER ----------------
attack_count = {}


# ---------------- LOG FUNCTION ----------------
def log_data(user, input_data, query):
    dt = datetime.datetime.now()

    date = dt.strftime("%Y-%m-%d")
    time = dt.strftime("%H:%M:%S")

    attack_keywords = ["or", "--", "union", "drop", "'='", "1=1"]
    is_attack = any(k in str(input_data).lower() for k in attack_keywords)

    status = "ATTACK" if is_attack else "NORMAL"

    # 🚨 BLOCK AFTER 2 ATTACKS
    if is_attack and user:
        attack_count[user] = attack_count.get(user, 0) + 1

        if attack_count[user] >= 2:
            if not is_blocked(user):
                block_user(user)

    with open(LOG_FILE, "a") as f:
        f.write(f"{date}|{time}|{user}|{input_data}|{query}|{status}\n")


# ---------------- HOME ----------------
@app.route('/')
def home():
    return redirect('/user-login')


# ---------------- USER LOGIN ----------------
@app.route('/user-login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # 🚫 BLOCK CHECK
        if is_blocked(username):
            flash("🚫 Your account is blocked!")
            return redirect('/user-login')

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM users 
            WHERE username=? AND password=? AND role='user'
        """, (username, password))

        user = cursor.fetchone()
        conn.close()

        if user:
            session['user'] = username
            session['role'] = 'user'
            return redirect('/product')
        else:
            flash("Invalid User Login")

    return render_template("user_login.html")


# ---------------- ADMIN LOGIN ----------------
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM users 
            WHERE username=? AND password=? AND role='admin'
        """, (username, password))

        admin = cursor.fetchone()
        conn.close()

        if admin:
            session['user'] = username
            session['role'] = 'admin'
            return redirect('/admin-dashboard')
        else:
            flash("Invalid Admin Login")

    return render_template("admin_login.html")


# ---------------- PRODUCT PAGE ----------------
@app.route('/product', methods=['GET', 'POST'])
def product():
    if session.get('role') != 'user':
        return redirect('/user-login')

    # 🚫 BLOCK CHECK
    if is_blocked(session.get('user')):
        session.clear()
        return redirect('/user-login')

    results = None

    if request.method == 'POST':
        pid = request.form['id']
        mode = request.form['mode']

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        if mode == "secure":
            query = "SELECT * FROM products WHERE id=?"
            cursor.execute(query, (pid,))
        else:
            query = f"SELECT * FROM products WHERE id='{pid}'"
            cursor.execute(query)

        results = cursor.fetchall()
        conn.close()

        log_data(session['user'], pid, query)

    return render_template("product.html", results=results)


# ---------------- ADMIN DASHBOARD ----------------
@app.route('/admin-dashboard')
def admin_dashboard():
    if session.get('role') != 'admin':
        return redirect('/admin-login')

    return render_template("admin_dashboard.html")


# ---------------- LOGS PAGE ----------------
@app.route('/logs')
def logs():
    if session.get('role') != 'admin':
        return redirect('/admin-login')

    with open(LOG_FILE) as f:
        logs = f.read()

    return render_template("logs.html", logs=logs)


# ---------------- BLOCKED USERS PAGE ----------------
@app.route('/blocked-users')
def blocked_users():
    if session.get('role') != 'admin':
        return redirect('/admin-login')

    with open(BLOCK_FILE) as f:
        users = f.read().splitlines()

    return render_template("blocked_users.html", users=users)


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/user-login')


# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)