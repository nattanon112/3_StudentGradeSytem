// User interface
const students = [];
const form = document.getElementById("form");
const nameInput = document.getElementById("name");
const scoresInput = document.getElementById("scores");
const error = document.getElementById("error");
function render() {
  const rows = document.getElementById("rows");
  rows.replaceChildren();
  for (const s of students) {
    const row = document.createElement("tr");
    for (const value of [s.name, s.scores.join(", "), s.total, s.average.toFixed(2), s.grade]) {
      const cell = document.createElement("td");
      cell.textContent = String(value);
      row.appendChild(cell);
    }
    rows.appendChild(row);
  }
  const result = extremes(students);
  const format = list => list.map(s => s.name + " (" + s.average.toFixed(2) + ")").join(", ") || "—";
  document.getElementById("high").textContent = "สูงสุด: " + format(result.high);
  document.getElementById("low").textContent = "ต่ำสุด: " + format(result.low);
}
form.addEventListener("submit", function(event) {
  event.preventDefault();
  error.textContent = "";
  try {
    const parts = scoresInput.value.split(",").map(s => s.trim());
    if (parts.some(s => s === "")) throw new Error("กรุณากรอกคะแนนให้ครบ");
    students.push(makeStudent(nameInput.value, parts.map(Number)));
    render();
    form.reset();
  } catch (e) {
    error.textContent = e.message;
  }
});
