from flask import Flask, render_template, request

app = Flask(__name__)

jobs = [
    {"title": "Software Developer", "location": "Hyderabad", "education": "B.Tech", "language": "English"},
    {"title": "Data Analyst", "location": "Bangalore", "education": "Degree", "language": "English"},
    {"title": "Web Designer", "location": "Chennai", "education": "Diploma", "language": "Telugu"}
]

@app.route("/", methods=["GET", "POST"])
def home():
    filtered_jobs = jobs
    if request.method == "POST":
        title = request.form.get("title", "").lower()
        location = request.form.get("location", "").lower()
        education = request.form.get("education", "").lower()
        language = request.form.get("language", "").lower()

        filtered_jobs = [
            job for job in jobs
            if title in job["title"].lower()
            and location in job["location"].lower()
            and education in job["education"].lower()
            and language in job["language"].lower()
        ]

    return render_template("index.html", jobs=filtered_jobs)

if __name__ == "__main__":
    app.run(debug=True)