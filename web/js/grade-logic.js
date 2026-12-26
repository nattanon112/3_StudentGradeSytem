// Business logic
function grade(average) {
  if (average >= 80) return "A";
  if (average >= 75) return "B+";
  if (average >= 70) return "B";
  if (average >= 65) return "C+";
  if (average >= 60) return "C";
  if (average >= 55) return "D+";
  if (average >= 50) return "D";
  return "F";
}
function makeStudent(name, scores) {
  if (!name.trim()) throw new Error("กรุณากรอกชื่อ");
  if (!scores.length || scores.some(s => !Number.isFinite(s) || s < 0 || s > 100)) {
    throw new Error("คะแนนต้องเป็นตัวเลขระหว่าง 0 ถึง 100");
  }
  let total = 0;
  for (const score of scores) total += score;
  const average = total / scores.length;
  return { name: name.trim(), scores: [...scores], total, average, grade: grade(average) };
}
function extremes(students) {
  if (!students.length) return { high: [], low: [] };
  let max = students[0].average, min = max;
  for (const s of students) {
    if (s.average > max) max = s.average;
    if (s.average < min) min = s.average;
  }
  return { high: students.filter(s => s.average === max), low: students.filter(s => s.average === min) };
}
