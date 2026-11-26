from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the Flask Git Lab!"

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    cgpa = request.form["cgpa"]
    marks = request.form["marks"]

    return f"Student: {name}, CGPA: {cgpa}, Marks: {marks}"

if __name__ == "__main__":
    app.run(debug=True)

print("changes")
