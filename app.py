from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    height = float(data["height"]) / 100
    weight = float(data["weight"])
    sleep = int(data["sleep"])
    activity = data["activity"]

    bmi = round(weight / (height * height), 1)

    if bmi < 18.5:
        status = "Gầy"
        advice = "Bạn nên ăn đủ chất và tăng cường dinh dưỡng."
    elif bmi < 25:
        status = "Bình thường"
        advice = "Thể trạng tốt, hãy duy trì thói quen hiện tại."
    elif bmi < 30:
        status = "Thừa cân"
        advice = "Nên giảm đồ ngọt và tăng vận động."
    else:
        status = "Béo phì"
        advice = "Nên vận động thường xuyên và ăn uống khoa học."

    if sleep < 6:
        advice += " Bạn ngủ hơi ít, nên ngủ 7–8 tiếng mỗi ngày."

    return jsonify({
        "bmi": bmi,
        "status": status,
        "advice": advice,
        "note": "AI chỉ mang tính tham khảo, không thay thế bác sĩ."
    })

if __name__ == "__main__":
    app.run()
