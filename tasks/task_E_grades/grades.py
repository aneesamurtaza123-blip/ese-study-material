"""Task E: Exam statistics

A teaching tool reads exam results from a text export (one line per
student, "name;points") and prints a short summary for the lecturer:
the number of students with points, the total points, and the best result.
Lines without points (students who did not take the exam) are skipped.

Lecturers report that the number of students and the best result are
always 0, although the total points look correct.

Your job: find out what goes wrong and fix it.
Run test_grades.py to check your solution.
"""


def read_points(lines):
    """Yield the points of every line that contains points."""
    for line in lines:
        name, _, value = line.partition(";")
        if value.strip():
            yield int(value)


def summary(lines):
    """Return a dict with the keys "count", "total" and "best"."""
    points = read_points(lines)
    total = sum(points)
    count = sum(1 for _ in points)
    best = max(points, default=0)
    return {"count": count, "total": total, "best": best}
