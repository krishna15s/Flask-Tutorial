from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello world"

@app.route("/about")
def about():
    return "welcome to about page"

@app.route("/users/<name>")
def users(name):
    return f" Hello {name}"

if __name__ == "__main__":
    app.run(debug = True)