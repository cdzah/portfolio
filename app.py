from flask import Flask, render_template, abort

app = Flask(__name__)

projects = [
    {
        "id": "day-trading-journal",
        "title": "Day Trading Journal",
        "tech": ["Java", "Spring Boot", "React", "H2 Database"],
        "short": "Automated options trading journal with analytics, P&L tracking, and risk management reporting.",
        "details": [
            "Built an automated options trading journal using React (frontend) and Spring Boot REST API (backend) with structured H2 database storage.",
            "Implemented data analysis and reporting features to process historical trade data, enabling identification of performance trends and risk management gaps.",
            "Designed a responsive dashboard with trade logging forms, P&L charts, and strategy tagging for improved decision consistency."
        ],
        "year": "Jan. 2026",
        "github": "https://github.com",
    },
    {
        "id": "portfolio",
        "title": "Personal Portfolio",
        "tech": ["Python", "Flask", "HTML", "CSS"],
        "short": "Full-stack personal portfolio using Python/Flask with dynamic routing, Jinja2 templating, and responsive UI.",
        "details": [
            "Designed and developed a full-stack personal portfolio using Python (Flask), implementing dynamic routing, Jinja2 templating, and structured project rendering.",
            "Engineered a responsive front-end interface with modern UI styling and deployed the application for public access to showcase technical projects and skills.",
        ],
        "year": "Feb. 2026",
        "github": "https://github.com",
    },
]

skills = {
    "Languages":   ["Python", "Java", "JavaScript", "SQL", "HTML/CSS"],
    "Frameworks":  ["Flask", "Spring Boot", "React", "Pandas"],
    "Tools":       ["Git", "Maven", "H2 / SQLite", "REST APIs"],
}

@app.route("/")
def index():
    return render_template("index.html", projects=projects, skills=skills)

@app.route("/project/<slug>")
def project(slug):
    p = next((x for x in projects if x["id"] == slug), None)
    if not p:
        abort(404)
    return render_template("project.html", project=p, all_projects=projects)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
