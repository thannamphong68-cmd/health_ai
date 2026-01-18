from Flask import Flask, render_template, request
from ai.health_ai import analyze_health

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    bmi = None
    name = None

    if request.method == "POST":
        name = request.form["name"]
        height = float(request.form["height"]) / 100
        weight = float(request.form["weight"])
        exercise = request.form["exercise"]

        bmi = round(weight / (height * height), 2)

        result = analyze_health(bmi, exercise)

    return render_template("index.html", result=result, bmi=bmi, name=name)

@app.route("/history")
def history():
    return render_template("history.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
@app.route("/chat")
def chat():
    return render_template("chat.html")
