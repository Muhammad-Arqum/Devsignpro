import os
import json
import re
import sqlite3
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ----------------------------
# Configuration
# ----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'assets/uploads')
DB_PATH = os.path.join(BASE_DIR, "database.db")
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__, static_folder=".", static_url_path="")
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
CORS(app)

# ----------------------------
# Database Setup (Updated for Contacts)
# ----------------------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Blogs Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS blogs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            image TEXT
        )
    ''')

    # Contacts Table (New)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            subject TEXT,
            phone TEXT,
            message TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

# ... (FAQ Code same as before) ...
# ... (Blog Routes same as before) ...

# ----------------------------
# Contact Routes (New)
# ----------------------------

@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    data = request.json
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO contacts (name, email, subject, phone, message) VALUES (?, ?, ?, ?, ?)',
                   (data.get('name'), data.get('email'), data.get('subject'), data.get('phone'), data.get('message')))
    conn.commit()
    conn.close()
    return jsonify({"message": "Message sent successfully!"})

@app.route('/get-contacts', methods=['GET'])
def get_contacts():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM contacts ORDER BY id DESC')
    rows = cursor.fetchall()
    conn.close()

    contacts = []
    for row in rows:
        contacts.append({
            "id": row["id"],
            "name": row["name"],
            "email": row["email"],
            "subject": row["subject"],
            "phone": row["phone"],
            "message": row["message"],
            "date": row["date"]
        })
    return jsonify(contacts)

@app.route('/delete-contact/<int:id>', methods=['DELETE'])
def delete_contact(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM contacts WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted successfully"})

# ... (Main run code same as before) ...

FAQ_PATH = os.path.join(BASE_DIR, "faqs.json")
with open(FAQ_PATH, "r", encoding="utf-8") as f:
    faq_data = json.load(f)

questions = [item["question"] for item in faq_data]
answers = [item["answer"] for item in faq_data]
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.json.get("message", "").lower().strip()
    if not user_input:
        return jsonify({"reply": "Please ask something."})
    for item in faq_data:
        for pattern in item.get("patterns", []):
            if re.search(r"\b" + re.escape(pattern.lower()) + r"\b", user_input):
                return jsonify({"reply": item["answer"]})
    user_vector = vectorizer.transform([user_input])
    similarity_scores = cosine_similarity(user_vector, question_vectors)
    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_match_index]
    if best_score < 0.3:
        return jsonify({"reply": "Sorry, I’m not sure about that. Please try asking in another way."})
    else:
        return jsonify({"reply": answers[best_match_index]})

@app.route('/add-blog', methods=['POST'])
def add_blog():
    try:
        title = request.form.get('title')
        description = request.form.get('description')
        category = request.form.get('category')
        file = request.files.get('image')
        filename = ""
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO blogs (title, description, category, image) VALUES (?, ?, ?, ?)',
                       (title, description, category, filename))
        conn.commit()
        conn.close()
        return jsonify({"message": "Blog added successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/get-blogs', methods=['GET'])
def get_blogs():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM blogs ORDER BY id DESC')
    rows = cursor.fetchall()
    conn.close()
    blogs = []
    for row in rows:
        blogs.append({
            "id": row["id"],
            "title": row["title"],
            "description": row["description"],
            "category": row["category"],
            "image": row["image"]
        })
    return jsonify(blogs)

@app.route('/delete-blog/<int:id>', methods=['DELETE'])
def delete_blog(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM blogs WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted successfully"})

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/<path:name>")
def serve_pages(name):
    return send_from_directory(".", name)

if __name__ == "__main__":
    app.run(debug=True, port=5000)