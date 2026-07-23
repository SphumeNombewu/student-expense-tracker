
from flask import Flask, render_template, request
from database.database import db
from models.user import User

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expensewise.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    ...

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        print("Email:", email)
        print("Password:", password)

    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
    
    