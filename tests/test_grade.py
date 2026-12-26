import unittest
from python.grade_logic import make_student, grade, extremes


class GradeTests(unittest.TestCase):
    def test_calculation(self):
        student = make_student("Anna", [80, 90, 85])
        self.assertEqual(student["total"], 255)
        self.assertEqual(student["average"], 85)
        self.assertEqual(student["grade"], "A")

    def test_grades(self):
        for score, expected in [(0,"F"),(50,"D"),(55,"D+"),(60,"C"),(65,"C+"),
                                (70,"B"),(75,"B+"),(80,"A"),(100,"A")]:
            with self.subTest(score=score):
                self.assertEqual(grade(score), expected)

    def test_validation(self):
        for scores in [[], [-1], [101], ["abc"], [True], [float("nan")]]:
            with self.subTest(scores=scores), self.assertRaises(ValueError):
                make_student("Anna", scores)
        with self.assertRaises(ValueError):
            make_student(" ", [80])

    def test_extremes(self):
        students = [make_student("Anna", [85]), make_student("Ben", [75]),
                    make_student("Cara", [85])]
        result = extremes(students)
        self.assertEqual([s["name"] for s in result["high"]], ["Anna", "Cara"])
        self.assertEqual(result["low"][0]["name"], "Ben")
        self.assertEqual(extremes([]), {"high": [], "low": []})


if __name__ == "__main__":
    unittest.main()
