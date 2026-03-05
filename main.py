from flask import request, Flask, render_template, url_for, redirect

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/", methods=["POST"])
def redirect_to_search():
    user_input = request.form['query']
    return redirect(url_for('search', query=user_input))

@app.route("/search_results/<query>")
def search(query):
    return f"You searched for: {query}"