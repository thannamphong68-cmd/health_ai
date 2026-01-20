let chart;

function analyzeBMI() {
    const h = document.getElementById("height").value;
    const w = document.getElementById("weight").value;

    fetch("/analyze", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({height: h, weight: w})
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            `BMI: <b>${data.bmi}</b><br>${data.result}`;
        updateChart(data.history);
    });
}

function updateChart(history) {
    const labels = history.map(h => h.time);
    const values = history.map(h => h.bmi);

    if (chart) chart.destroy();

    chart = new Chart(document.getElementById("bmiChart"), {
        type: "line",
        data: {
            labels: labels,
            datasets: [{
                label: "BMI",
                data: values,
                borderWidth: 2
            }]
        }
    });
}

function toggleIntro() {
    const intro = document.getElementById("intro");
    intro.style.display = intro.style.display === "none" ? "block" : "none";
}
