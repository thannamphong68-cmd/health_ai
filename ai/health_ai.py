import random

def analyze_health(bmi, exercise):
    responses = []

    if bmi < 18.5:
        responses.append("📉 Chỉ số BMI cho thấy bạn đang thiếu cân.")
        responses.append("🥗 Bác sĩ khuyên bạn nên ăn đủ 3 bữa, tăng đạm và tinh bột tốt.")
    elif bmi < 25:
        responses.append("✅ BMI của bạn nằm trong ngưỡng lý tưởng.")
        responses.append("💪 Hãy duy trì thói quen vận động đều đặn nhé.")
    else:
        responses.append("⚠️ BMI cho thấy bạn đang thừa cân.")
        responses.append("🏃‍♂️ Bác sĩ khuyên tăng vận động và hạn chế đồ ngọt.")

    if exercise == "ít":
        responses.append("⏰ Bạn nên vận động ít nhất 30 phút mỗi ngày.")
    elif exercise == "vừa":
        responses.append("👍 Mức vận động hiện tại khá tốt.")
    else:
        responses.append("🔥 Rất tuyệt! Bạn có lối sống năng động.")

    random.shuffle(responses)
    return responses
