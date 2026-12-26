import math


def grade(average):
    for minimum, letter in [(80, "A"), (75, "B+"), (70, "B"), (65, "C+"),
                            (60, "C"), (55, "D+"), (50, "D")]:
        if average >= minimum:
            return letter
    return "F"


def make_student(name, scores):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Enter a student name.")
    if not isinstance(scores, list) or not scores:
        raise ValueError("Enter at least one score.")
    for score in scores:
        if type(score) not in (int, float) or not 0 <= score <= 100 or not math.isfinite(score):
            raise ValueError("Scores must be numbers between 0 and 100.")
    total = 0
    for score in scores:
        total += score
    average = total / len(scores)
    return {"name": name.strip(), "scores": scores.copy(), "total": total,
            "average": average, "grade": grade(average)}


def extremes(students):
    if not students:
        return {"high": [], "low": []}
    maximum = minimum = students[0]["average"]
    for student in students:
        maximum = max(maximum, student["average"])
        minimum = min(minimum, student["average"])
    return {"high": [s for s in students if s["average"] == maximum],
            "low": [s for s in students if s["average"] == minimum]}
