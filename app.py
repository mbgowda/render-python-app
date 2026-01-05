from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Deployed using VS Code, Git & Render 🚀"

if __name__ == "__main__":
    app.run()
