
from flask import Flask, render_template, request, jsonify
from ai_model import get_solution

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/helpdesk", methods=["POST"])
def helpdesk():
    data = request.get_json(silent=True) or {}
    problem = data.get("problem", "").strip()

    if not problem:
        return jsonify({
            "solution": "Please enter your IT problem."
        }), 400

    solution = get_solution(problem)

    return jsonify({
        "solution": solution
    })

if __name__ == "__main__":
    app.run(debug=True)
