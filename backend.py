from fastapi import FastAPI, Form
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
import sqlite3
from datetime import datetime
import random

app = FastAPI()

# -----------------------------
# DATABASE SETUP
# -----------------------------
conn = sqlite3.connect("posts.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    link TEXT,
    summary TEXT,
    category TEXT,
    score INTEGER,
    created_at TEXT
)
""")
conn.commit()


# -----------------------------
# CLASSIFICATION + SCORING ENGINE
# -----------------------------
def classify_and_score(text: str):
    words = text.lower().split()
    category_scores = {}
    matched_keywords = {}

    categories = {
        "Tech": ["python", "coding", "github", "programming", "software", "ai", "developer"],
        "Fitness": ["workout", "gym", "fitness", "exercise", "training", "muscle"],
        "Health": ["health", "diet", "wellness", "meditation"],
        "Food": ["recipe", "cooking", "food", "kitchen", "chef", "bake"],
        "Travel": ["travel", "trip", "vacation", "tour", "journey", "explore"],
        "Education": ["study", "exam", "education", "tutorial", "course", "lecture"],
        "Motivation": ["motivation", "inspire", "success", "mindset", "discipline"]
    }

    for category in categories:
        category_scores[category] = 0
        matched_keywords[category] = []

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in words:
                category_scores[category] += 2
                matched_keywords[category].append(keyword)

    best_category = max(category_scores, key=category_scores.get)
    best_score = category_scores[best_category]

    if len(text) > 40:
        best_score += 1

    if best_score == 0:
        best_category = "General"

    explanation = (
        f"Categorized as {best_category} because keywords detected: "
        f"{', '.join(matched_keywords[best_category]) if matched_keywords[best_category] else 'none'}"
    )

    return best_category, best_score, explanation


# -----------------------------
# REQUEST MODEL
# -----------------------------
class SaveRequest(BaseModel):
    link: str


# -----------------------------
# SAVE VIA API
# -----------------------------
@app.post("/save")
def save_post(data: SaveRequest):
    text = data.link.strip()
    category, score, explanation = classify_and_score(text)

    cursor.execute(
        "INSERT INTO posts (link, summary, category, score, created_at) VALUES (?, ?, ?, ?, ?)",
        (text, explanation, category, score,
         datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()

    return {
        "status": "saved",
        "category": category,
        "summary": explanation
    }


# -----------------------------
# GET ALL POSTS
# -----------------------------
@app.get("/all")
def get_all():
    cursor.execute("SELECT * FROM posts ORDER BY id DESC")
    rows = cursor.fetchall()

    return [
        {
            "id": row[0],
            "link": row[1],
            "summary": row[2],
            "category": row[3],
            "score": row[4],
            "created_at": row[5],
        }
        for row in rows
    ]


# -----------------------------
# SEARCH POSTS
# -----------------------------
@app.get("/search")
def search_posts(q: str):
    cursor.execute(
        "SELECT * FROM posts WHERE link LIKE ? OR category LIKE ? ORDER BY id DESC",
        ('%' + q + '%', '%' + q + '%')
    )
    rows = cursor.fetchall()

    return [
        {
            "id": row[0],
            "link": row[1],
            "summary": row[2],
            "category": row[3],
            "score": row[4],
            "created_at": row[5],
        }
        for row in rows
    ]


# -----------------------------
# SMART RESURFACING
# -----------------------------
@app.get("/resurface")
def resurface():
    cursor.execute("SELECT * FROM posts ORDER BY score DESC LIMIT 1")
    row = cursor.fetchone()

    if not row:
        return {"message": "No posts yet"}

    return {
        "id": row[0],
        "link": row[1],
        "summary": row[2],
        "category": row[3],
        "score": row[4],
        "created_at": row[5],
    }


# -----------------------------
# RANDOM POST
# -----------------------------
@app.get("/random")
def random_post():
    cursor.execute("SELECT * FROM posts")
    rows = cursor.fetchall()

    if not rows:
        return {"message": "No posts yet"}

    row = random.choice(rows)

    return {
        "id": row[0],
        "link": row[1],
        "summary": row[2],
        "category": row[3],
        "score": row[4],
        "created_at": row[5],
    }


# -----------------------------
# CLUSTERS ENDPOINT
# -----------------------------
@app.get("/clusters")
def get_clusters():
    cursor.execute("SELECT * FROM posts ORDER BY id DESC")
    rows = cursor.fetchall()

    clusters = {}

    for row in rows:
        post = {
            "id": row[0],
            "link": row[1],
            "summary": row[2],
            "category": row[3],
            "score": row[4],
            "created_at": row[5],
        }

        if post["category"] not in clusters:
            clusters[post["category"]] = []

        clusters[post["category"]].append(post)

    return clusters


# -----------------------------
# TWILIO WEBHOOK
# -----------------------------
@app.post("/twilio", response_class=PlainTextResponse)
def twilio_webhook(Body: str = Form(...)):
    text = Body.strip()
    category, score, explanation = classify_and_score(text)

    cursor.execute(
        "INSERT INTO posts (link, summary, category, score, created_at) VALUES (?, ?, ?, ?, ?)",
        (text, explanation, category, score,
         datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()

    return "Saved successfully to your dashboard!"