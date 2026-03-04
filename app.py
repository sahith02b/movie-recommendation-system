import os
from flask import Flask, render_template, request
from content_based import recommend_movies

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = None

    if request.method == "POST":
        movie_name = request.form["movie"]
        recommendations = recommend_movies(movie_name)

    return render_template("index.html", recommendations=recommendations)

##if __name__ == "__main__":
    #app.run(host="0.0.0.0", port=5000, debug=True)
    import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))