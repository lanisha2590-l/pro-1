from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import firebase_admin
from firebase_admin import credentials, firestore

# --- Flask App Setup ---
app = Flask(__name__)

# --- Gemini API Setup ---
genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel("gemini-pro")

# --- Firebase Setup ---
cred = credentials.Certificate("firebase-credentials.json")
firebase_admin.initialize_app(cred)
db = firestore.client()
favorites_ref = db.collection("favorites")

# --- Routes ---
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/inspire", methods=["POST"])
def inspire():
    try:
        prompt = "Give one motivational quote or tip for someone feeling low or stressed about exams."
        response = model.generate_content(prompt)
        quote = response.text.strip()
        return jsonify({"quote": quote})
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route("/save", methods=["POST"])
def save_quote():
    try:
        quote = request.json.get("quote")
        favorites_ref.add({"quote": quote})
        return jsonify({"message": "Quote saved successfully"})
    except Exception as e:
        return jsonify({"error": str(e)})

# --- Run Server ---
if __name__ == "__main__":
    app.run(debug=True)
