let history = JSON.parse(localStorage.getItem("bmi_history") || "[]");
let chart;

function analyze() {
  fetch("/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      height: height.value,
      weight: weight.value,
      sleep: sleep.value,
      activity: activity.value
    })
  })
  .then(res => res.json())
  .then(data => {
    addChat(`BMI của bạn là ${data.bmi} (${data.status}). ${data.advice}`);
    history.push({time: new Date().toLocaleString(), bmi: data.bmi});
    localStorage.setItem("bmi_history", JSON.stringify(history));
    drawChart();
  });
}

function addChat(text) {
  chat.innerHTML += `<div class="bubble">${text}</div>`;
}

function drawChart() {
  const labels = history.map(h => h.time);
  const data = history.map(h => h.bmi);

  if (chart) chart.destroy();
  chart = new Chart(bmiChart, {
    type: "line",
    data: {
      labels: labels,
      datasets: [{
        label: "BMI",
        data: data,
        borderWidth: 2
      }]
    }
  });
}

function resetData() {
  localStorage.clear();
  location.reload();
}

drawChart();
