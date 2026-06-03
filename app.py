from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():

    user_message = request.json["message"].lower()

    if "hi" in user_message or "hello" in user_message:
        response = "Hello! How can I help you?"

    elif "ai" in user_message:
        response = "Artificial Intelligence is the field of creating systems that can perform tasks that normally require human intelligence."

    elif "machine learning" in user_message:
        response = "Machine learning is a branch of AI that learns patterns from data."

    elif "python" in user_message:
        response = "Python is a popular programming language used in AI, data science, and web development."

    elif "internship" in user_message:
        response = "Build projects, improve your CV, create a GitHub portfolio, and apply consistently."

    elif "cv" in user_message:
        response = "Keep your CV concise, highlight projects, skills, and achievements."

    else:
        response = "I'm still learning. Try asking about AI, Python, machine learning, internships, or CVs."

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)