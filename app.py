from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
SECRET_KEY = os.environ.get('SECRET_KEY', 'moroccan-darija-academy-secret')
    app.secret_key = SECRET_KEY

SUBSCRIBERS_FILE = 'subscribers.json'

def load_subscribers():
    if os.path.exists(SUBSCRIBERS_FILE):
        with open(SUBSCRIBERS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_subscriber(email, name):
    subscribers = load_subscribers()
    subscribers.append({'email': email, 'name': name, 'date': datetime.now().isoformat()})
    with open(SUBSCRIBERS_FILE, 'w') as f:
        json.dump(subscribers, f, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form.get('email', '').strip()
    name = request.form.get('name', '').strip()
    if email:
        save_subscriber(email, name)
        flash('🎉 You\'re in! Welcome to the Moroccan Darija Academy community.', 'success')
    return redirect(url_for('index') + '#community')

@app.route('/buy')
def buy():
    return redirect('https://gumroad.com')  # Replace with your real Gumroad link

if __name__ == '__main__':
    host = os.environ.get('HOST', '0.0.0.0')
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host=host, port=port)
