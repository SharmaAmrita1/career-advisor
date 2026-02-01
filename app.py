from flask import Flask, render_template, request
from models.text_analysis import analyze_text
from models.image_analysis import analyze_image
from models.behavior_analysis import behavior_score
import os

app = Flask(__name__)
UPLOAD_FOLDER = "static"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text_input = request.form["interest"]
        clicked = request.form["clicked"]

        text_scores = analyze_text(text_input)
        behavior_scores = behavior_score(clicked)

        image_text = ""
        if "certificate" in request.files:
            img = request.files["certificate"]
            path = os.path.join(app.config["UPLOAD_FOLDER"], img.filename)
            img.save(path)
            image_text = analyze_image(path)
            image_scores = analyze_text(image_text)
        else:
            image_scores = {}

        final_scores = {}
        for career in text_scores:
            final_scores[career] = (
                text_scores.get(career, 0)
                + image_scores.get(career, 0)
                + behavior_scores.get(career, 0)
            )

        best_career = max(final_scores, key=final_scores.get)

        return render_template("result.html", career=best_career)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
