from flask import Flask, render_template, request
from google import genai
import os

app = Flask(__name__)

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
)

@app.route("/", methods=["GET", "POST"])
def home():
    topic = ""
    lesson = ""

    if request.method == "POST":
        topic = request.form["topic"]

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Create a lesson plan for {topic}."
        )

        lesson = response.text

    return render_template(
        "index.html",
        topic=topic,
        lesson=lesson
    )

if __name__ == "__main__":
    app.run(debug=True)