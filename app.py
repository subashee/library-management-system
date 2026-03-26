from flask import Flask, render_template, request, redirect
from datetime import date, timedelta

app = Flask(__name__)

books = [
    {"id":1,"name":"Python Programming","author":"Guido van Rossum","status":"available","issue":None,"return":None},
    {"id":2,"name":"Clean Code","author":"Robert Martin","status":"available","issue":None,"return":None},
    {"id":3,"name":"Java Programming","author":"James Gosling","status":"available","issue":None,"return":None},
    {"id":4,"name":"C Programming","author":"Dennis Ritchie","status":"available","issue":None,"return":None},
    {"id":5,"name":"Algorithms","author":"Thomas Cormen","status":"available","issue":None,"return":None}
]

# LOGIN
@app.route("/", methods=["GET","POST"])
def login():
    if request.method=="POST":
        return redirect("/dashboard")
    return render_template("login.html")

# DASHBOARD
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# BOOKS
@app.route("/books")
def books_page():
    return render_template("books.html", books=books)

# ADD
@app.route("/add_page")
def add_page():
    return render_template("add.html")

@app.route("/add", methods=["POST"])
def add():
    books.append({
        "id": len(books)+1,
        "name": request.form["name"],
        "author": request.form["author"],
        "status": "available",
        "issue": None,
        "return": None
    })
    return redirect("/books")

# ISSUE
@app.route("/issue", methods=["POST"])
def issue():
    book_id = int(request.form["book"])
    for b in books:
        if b["id"] == book_id:
            b["status"] = "issued"
            b["issue"] = date.today()
            b["return"] = date.today() + timedelta(days=5)
    return redirect("/issue_page")

@app.route("/issue_page")
def issue_page():
    return render_template("issue.html", books=books)

# RETURN
@app.route("/return")
def return_page():
    return render_template("return.html", books=books)

@app.route("/return_book/<int:id>")
def return_book(id):
    for b in books:
        if b["id"] == id:
            b["status"] = "available"
            b["issue"] = None
            b["return"] = None
    return redirect("/return")

# HISTORY
@app.route("/history")
def history():
    return render_template("history.html", books=books)

app.run(debug=True)