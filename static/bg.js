let chart;

function analyze() {
  let h = document.getElementById("height").value / 100;
  let w = document.getElementById("weight").value;
  let bmi = (w / (h * h)).toFixed(2);

  let status = bmi < 18.5 ? "Gầy"
    : bmi < 23 ? "Bình thường"
    : bmi < 25 ? "Thừa cân"
    : "Nguy cơ cao";

  document.getElementById("result").innerHTML =
    `<b>BMI:</b> ${bmi} – ${status}<br>
     ⚠️ Chỉ mang tính tham khảo`;

  saveHistory(bmi);
  loadHistory();
  updateChart();
  aiAutoComment(bmi);
}

function aiAutoComment(bmi) {
  let msg = "AI: ";
  if (bmi < 18.5) msg += "Bạn nên cải thiện dinh dưỡng.";
  else if (bmi < 23) msg += "Thể trạng khá tốt, hãy duy trì.";
  else msg += "Nên theo dõi sức khỏe và vận động đều.";

  addChat(msg);
}

function sendChat() {
  let input = document.getElementById("chat-input");
  addChat("Bạn: " + input.value);
  addChat("AI: Tôi là AI hỗ trợ sức khỏe, bạn có thể hỏi thêm về lối sống lành mạnh.");
  input.value = "";
}

function addChat(text) {
  let box = document.getElementById("chat-box");
  let p = document.createElement("p");
  p.textContent = text;
  box.appendChild(p);
  box.scrollTop = box.scrollHeight;
}

function updateChart() {
  let data = JSON.parse(localStorage.getItem("bmiHistory")) || [];
  let labels = data.map(i => i.time);
  let values = data.map(i => i.bmi);

  if (chart) chart.destroy();
  chart = new Chart(document.getElementById("bmiChart"), {
    type: "line",
    data: {
      labels,
      datasets: [{
        label: "BMI",
        data: values,
        borderColor: "cyan"
      }]
    }
  });
}

function toggleIntro() {
  let i = document.getElementById("intro");
  i.style.display = i.style.display === "none" ? "block" : "none";
}

function toggleDark() {
  document.body.classList.toggle("dark");
}

loadHistory();
updateChart();
