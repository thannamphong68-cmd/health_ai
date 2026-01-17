from flask import Flask, render_template, request, session
from ai.health_ai import analyze_health

app = Flask(__name__)
app.secret_key = "health_ai_secret"

@app.route("/", methods=["GET", "POST"])
def home():
    advice = []
    bmi = None
    chat_history = session.get("chat", [])

    if request.method == "POST":
        username = request.form.get("username")
        weight = float(request.form.get("weight"))
        height = float(request.form.get("height")) / 100
        sleep = int(request.form.get("sleep"))
        exercise = int(request.form.get("exercise"))

        bmi = round(weight / (height * height), 2)

        data = {
            "bmi": bmi,
            "sleep": sleep,
            "exercise": exercise
        }

        advice = analyze_health(data)

        chat_history.append({
            "user": username,
            "bmi": bmi,
            "advice": advice
        })

        session["chat"] = chat_history

    return render_template(
        "index.html",
        advice=advice,
        bmi=bmi,
        chat=chat_history
    )

if __name__ == "__main__":
    app.run(debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
