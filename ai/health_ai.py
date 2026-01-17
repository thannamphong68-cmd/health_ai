import random

def analyze_health(data):
    bmi = data["bmi"]
    sleep = data["sleep"]
    exercise = data["exercise"]

    advice = []

    if bmi < 18.5:
        advice.append(random.choice([
            "⚠️ Bạn hơi gầy, hãy bổ sung dinh dưỡng.",
            "🥛 Cơ thể bạn cần thêm năng lượng."
        ]))
    elif bmi < 25:
        advice.append(random.choice([
            "✅ BMI lý tưởng, hãy duy trì nhé!",
            "💪 Sức khỏe của bạn đang rất ổn."
        ]))
    else:
        advice.append(random.choice([
            "⚠️ BMI cao, cần chú ý ăn uống.",
            "🥗 Hãy giảm đồ ngọt và dầu mỡ."
        ]))

    if sleep < 7:
        advice.append("😴 Bạn nên ngủ ít nhất 7–8 tiếng/ngày.")

    if exercise < 3:
        advice.append("🏃‍♂️ Nên tập thể dục ít nhất 3 buổi/tuần.")

    advice.append(random.choice([
        "🌱 Sức khỏe là tài sản quý giá nhất.",
        "✨ Hãy yêu cơ thể của mình mỗi ngày!"
    ]))

    return advice
