from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_cors import CORS
import json, os, threading, webbrowser

from chatbot_logic import get_response

app = Flask(__name__)
CORS(app)
app.secret_key = "mewar_secret_key_2024"

USERS_FILE  = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.json")
COURSES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "courses.json")

# ── User helpers ──────────────────────────────────────────────────────────────
def load_users():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=2)

# ── Routes ────────────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return redirect(url_for('chatbot') if "username" in session else url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        users = load_users()
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('chatbot'))
        return render_template("login.html", error="Invalid username or password.")
    return render_template("login.html")

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == "POST":
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        if not username or not password:
            return render_template("signup.html", error="Username and password are required.")
        users = load_users()
        if username in users:
            return render_template("signup.html", error="Username already exists.")
        users[username] = password
        save_users(users)
        return redirect(url_for('login'))
    return render_template("signup.html")

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/chatbot')
def chatbot():
    if "username" not in session:
        return redirect(url_for('login'))
    return render_template("chatbot.html", username=session['username'])

@app.route('/get_response', methods=['POST'])
def chatbot_reply():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"reply": "Please type a message!"})
    reply = get_response(user_message)
    return jsonify({"reply": reply})

@app.route('/ping')
def ping():
    return jsonify({"status": "ok", "message": "MewarBot server is running!"})

if __name__ == "__main__":
    def open_browser():
        webbrowser.open("http://127.0.0.1:5000/login")
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True, use_reloader=False)
