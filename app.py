from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

USERNAME = "admin"
PASSWORD = "password"

FRUITS = {
    "apple": {"description": "Apples are nutritious.", "image": "apple.jpg"},
    "banana": {"description": "Bananas are rich in potassium.", "image": "banana.jpg"},
    "cherry": {"description": "Cherries are small, red, and sweet.", "image": "cherry.jpg"}
}

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == USERNAME and request.form["password"] == PASSWORD:
            session["user"] = USERNAME
            return redirect(url_for("dashboard"))
        else:
            return "Invalid credentials!"
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html", user=session["user"])
    return redirect(url_for("login"))

@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "POST":
        keyword = request.form["keyword"].lower()
        results = {k:v for k,v in FRUITS.items() if keyword in k.lower()}
        return render_template("search.html", results=results, keyword=keyword)
    return render_template("search.html", results=None)

@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form["name"]
        feedback = request.form["feedback"]
        return f"Thanks {name}, your feedback '{feedback}' was received!"
    return render_template("form.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
