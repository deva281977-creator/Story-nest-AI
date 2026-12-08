from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai
import sqlite3
import os
import time
from datetime import datetime

# Load environment variables
load_dotenv()

app = Flask(__name__)

# ---------------- GEMINI API ----------------

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please check your .env file."
    )

client = genai.Client(api_key=api_key)


# ---------------- DATABASE ----------------

DATABASE = "database/storynest.db"


def init_db():
    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            child_name TEXT NOT NULL,
            age INTEGER,
            animal TEXT,
            hobby TEXT,
            personality TEXT,
            mood TEXT,
            theme TEXT,
            story TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- STORY HISTORY ----------------

@app.route("/stories")
def stories():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM stories
        ORDER BY id DESC
    """)

    saved_stories = cursor.fetchall()

    connection.close()

    return render_template(
        "stories.html",
        stories=saved_stories
    )


# ---------------- VIEW ONE STORY ----------------

@app.route("/story/<int:story_id>")
def view_story(story_id):

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM stories WHERE id = ?",
        (story_id,)
    )

    story = cursor.fetchone()

    connection.close()

    if story is None:
        return "Story not found", 404

    return render_template(
        "single_story.html",
        story=story
    )


# ---------------- DELETE STORY ----------------

@app.route("/delete/<int:story_id>", methods=["POST"])
def delete_story(story_id):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM stories WHERE id = ?",
        (story_id,)
    )

    connection.commit()
    connection.close()

    return render_template(
        "delete_success.html"
    )


# ---------------- GENERATE STORY ----------------

@app.route("/generate", methods=["POST"])
def generate():

    # Get information from the form
    child_name = request.form["child_name"]
    age = request.form["age"]
    animal = request.form["animal"]
    hobby = request.form["hobby"]
    personality = request.form["personality"]
    mood = request.form["mood"]
    theme = request.form["theme"]

    # ---------------- AI PROMPT ----------------

    prompt = f"""
You are StoryNest AI, a creative bedtime story generator for children.

Create a completely original bedtime story using this child profile:

Child name: {child_name}
Age: {age}
Favorite animal: {animal}
Favorite hobby: {hobby}
Personality: {personality}
Current mood: {mood}
Story theme: {theme}

Instructions:
- Make the child the main character.
- Make the story suitable for a {age}-year-old child.
- Use simple and friendly language.
- Include the favorite animal naturally.
- Include the child's hobby naturally.
- Reflect the child's personality.
- Match the child's mood.
- Follow the selected theme.
- Make the story imaginative and memorable.
- Give the story a warm and positive ending.
- Include a simple moral lesson.
- Do not include violence, frightening content, or inappropriate content.
- Create a creative title.

Format the response as:

TITLE:
[story title]

STORY:
[complete bedtime story]

MORAL:
[one simple lesson]
"""

    # ---------------- GENERATE STORY ----------------

    story = None

    for attempt in range(3):

        try:

            print(f"Generating story... Attempt {attempt + 1}/3")

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

            story = response.text

            print("Story generated successfully!")

            break

        except Exception as e:

            print(f"Gemini attempt {attempt + 1} failed: {e}")

            if attempt < 2:
                print("Retrying in 3 seconds...")
                time.sleep(3)

    # ---------------- IF GENERATION FAILS ----------------

    if story is None:

        print("Story generation failed after 3 attempts.")

        return render_template(
            "story.html",
            child_name=child_name,
            story="""
Sorry! StoryNest AI could not generate your story right now.

Please wait a few seconds and try again.
"""
        )

    # ---------------- SAVE STORY ----------------

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO stories (
            child_name,
            age,
            animal,
            hobby,
            personality,
            mood,
            theme,
            story,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        child_name,
        age,
        animal,
        hobby,
        personality,
        mood,
        theme,
        story,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()

    print("Story saved to database!")

    # ---------------- SHOW STORY ----------------

    return render_template(
        "story.html",
        child_name=child_name,
        story=story
    )


# ---------------- START APPLICATION ----------------

if __name__ == "__main__":

    init_db()

    app.run(debug=True)