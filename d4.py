from google import genai
from dotenv import load_dotenv
import os
# Load environment variables
load_dotenv()

# Get the API key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

print("Gemini client configured successfully!")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello Gemini! Introduce yourself in one sentence."
)

print(response.text)

from flask import Flask, render_template,request,session
app = Flask(__name__, template_folder="templates")
flask_secret = os.getenv("FLASK_SECRET_KEY")
app.secret_key = flask_secret
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/hello")
def hello():
    return """
    <h1>Hello! Welcome to my website! 🎉</h1>
    <p>I'm learning Full-Stack Python Development!</p>
    <a href="/">Go back to my profile</a>
    """
@app.route("/welcome")
def welcome():
    name = "Ramya"
    course = "Full-Stack Python Development"
    goal = "Build AI-powered websites"

    return render_template(
        "welcome.html",
        student_name=name,
        course_name=course,
        career_goal=goal
    )
@app.route("/form")
def form():
    return render_template("form.html")
@app.route("/greet", methods=["POST"])
def greet():
    name = request.form["username"]
    return render_template("greeting.html", username=name)
@app.route("/contact")
def contact():
    return "<h1>Contact Me</h1>"
@app.route("/about")
def about():
    return """<h1>About Me</h1>
    <p>I am learning Full-Stack Python Development!<p>
    """
@app.route("/chat", methods=["GET", "POST"])
def chat():
    if "chat_history" not in session:
        session["chat_history"] = []
    if request.method == "POST":
        message = request.form.get("user_message", "").strip()
        if message:
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=message
                )
                reply = response.text or "I couldn't generate a response."
            except Exception as e:
                reply = "Sorry, something went wrong. Please try again."
                print("Gemini error:", e)
            session["chat_history"].append({"user": message, "bot": reply})
            session.modified = True


    return render_template(
    "chat.html",
    chat_history=session["chat_history"])


if __name__ == "__main__":
    app.run(debug=True)

