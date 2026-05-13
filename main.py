# BLUEPRINT | DONT EDIT
from flask import Flask, render_template, request
import json

app = Flask("JobScraper")


def load_jobs():
    with open("jobs.json", "r", encoding="utf-8") as f:
        return json.load(f)
# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search")
def search():
    keyword = request.args.get("keyword")
    if not keyword:
        return render_template("home.html")

    all_jobs = load_jobs()
    results = []

    for job in all_jobs:
        if keyword.lower() in job['title'].lower() or \
           keyword.lower() in job['description'].lower():
            results.append(job)

    return render_template("search.html", keyword=keyword, jobs=results)

# /YOUR CODE


# BLUEPRINT | DONT EDIT
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)
# /BLUEPRINT
