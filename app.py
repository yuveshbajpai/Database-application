from flask import Flask,request,redirect,url_for,render_template
from database import get_db_connection
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///db.sqlite3"

db=SQLAlchemy(app)

class User(db.Model):

    id = db.Column(db.Integer,primary_key=True)

    name = db.Column(db.String(100))

    date_joined = db.Column(db.DateTime)

# new code added
@app.route("/")

def home():

    return "Flask Running"

if  __name__ =="__main__":

    app.run(debug=True)
# # to activate flask env file use pip install python-dotenv 
# #to install flask use pip install flask

# app=Flask(__name__)


# @app.route("/")
# def index():
#     Connection=get_db_connection()

#     students=Connection.execute(
#         "SELECT * FROM students"
#     ).fetchall()

#     Connection.close()

#     return render_template("index.html", students=students)

# @app.route("/add", methods=["GET","POST"])
# def add_students():
#     if request.method == "POST":
#        name =request.form["name"]
#        email = request.form["email"]
#        course = request.form["course"]

#        connection = get_db_connection()

#        connection.execute(
#            "INSERT INTO students (name,email,course) values (?,?,?)", (name, email, course)
#        )
#        connection.commit()
#        connection.close()

#        return redirect("/")
#     return render_template("addstudents.html")

# @app.route("/delete/<int:id>")
# def delete_students(id):
#     connection = get_db_connection()

#     connection.execute(
#         "DELETE FROM students WHERE id= ?", (id,)
#     )

#     connection.commit()
#     connection.close()

#     return redirect("/")

# @app.route("/")
# def home():
#       return "<h1>Welcome to Home page<h1>"

# @app.route("/login" , methods= ["GET","POST"])
# def login():
#       if request.method=="POST":
#             username = request.form.get("username")
#             if username:
#                return redirect(url_for("home"))
#       return """<h1>login page</h1>
#       <form method="POST">
#       <input type="text" name="username" placeholder="enter your name">
#       <button type="submit">Login</button>
#       </form>
#       """

# @app.route("/dynamic/<user>")
# @app.route("/dynamic" , defaults= {"user":"default"} )
# def dynamic(user):
#       return f"<h1>The user entered : {user}<h1>"


# @app.route("/query")
# def query():
#       hello = request.args.get("hello")
#       world= request.args.get("python")
#       return f"<h1> the output is : {hello} and {world}<h1>"