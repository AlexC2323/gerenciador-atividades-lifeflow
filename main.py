from flask import Flask, render_template

lifeflow = Flask(__name__)

@lifeflow.route("/")

def homepage():
    return render_template("homepage.hmtl")

@lifeflow.route("/user/<name>")
def user(name):
    return render_template("user.html", name=name)

if __name__ == "__main__":
    lifeflow.run(debug=True)