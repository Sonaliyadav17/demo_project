const textArea = document.getElementById("postText");
const charCount = document.getElementById("charCount");
const analyzeBtn = document.getElementById("analyzeBtn");
let chartInstance = null;

textArea.addEventListener("input", () => {
  charCount.textContent = `${textArea.value.length} / 3000`;
});

analyzeBtn.addEventListener("click", async () => {
  const text = textArea.value.trim();
  const era = document.getElementById("eraSelect").value;
  if (text.length < 3) {
    alert("Please enter a little more text to analyse.");
    return;
  }
  analyzeBtn.disabled = true;
  analyzeBtn.querySelector("span").textContent = "Analysing...";
  try {
    const response = await fetch("/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({text, era})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not analyse this text.");
    showResults(data);
  } catch (error) {
    alert(error.message);
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.querySelector("span").textContent = "Run text analysis";
  }
});

function showResults(data) {
  document.getElementById("emptyState").classList.add("hidden");
  document.getElementById("results").classList.remove("hidden");
  document.getElementById("prediction").textContent = data.category;
  document.getElementById("score").textContent = `${data.score}%`;
  document.getElementById("eraValue").textContent = data.era;
  document.getElementById("resultEra").textContent = `Analysis completed · ${data.era}`;
  document.getElementById("noticeText").textContent = data.notice;

  const labels = Object.keys(data.indicators);
  const values = Object.values(data.indicators);
  const list = document.getElementById("indicatorList");
  list.innerHTML = "";
  labels.forEach((label, i) => {
    const row = document.createElement("div");
    row.className = "indicator-row";
    const name = document.createElement("span");
    name.textContent = label;
    const count = document.createElement("b");
    count.textContent = values[i];
    row.append(name, count);
    list.appendChild(row);
  });

  const ctx = document.getElementById("indicatorChart").getContext("2d");
  if (chartInstance) chartInstance.destroy();
  chartInstance = new Chart(ctx, {
    type: "bar",
    data: {
      labels,
      datasets: [{
        label: "Keyword count",
        data: values,
        backgroundColor: ["#7C8CF8", "#A58AF2", "#65B7C8", "#E9B66B", "#E58E9D"],
        borderRadius: 7,
        maxBarThickness: 34
      }]
    },
    options: {
      responsive: true,
      plugins: {legend: {display: false}},
      scales: {
        x: {grid: {display: false}, ticks: {color: "#788196"}},
        y: {beginAtZero: true, ticks: {stepSize: 1, color: "#788196"}, grid: {color: "#edf0f5"}}
      }
    }
  });
}
