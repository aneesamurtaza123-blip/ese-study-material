"""Task C: Timetable

A tutoring app lists the sessions of a day and finds the first session
that starts at or after a given time. Times are written as "H:MM" or
"HH:MM", for example "9:30" or "14:05".

Tutors complain that in the morning the app often suggests the wrong
session, while in the afternoon everything seems fine.

Your job: find out what goes wrong and fix it.
Run test_timetable.py to check your solution.
"""


def sort_sessions(sessions):
    """Return the sessions sorted by start time.

    Each session is a dict with the keys "title" and "start".
    """
    return sorted(sessions, key=lambda s: s["start"])


def next_session(sessions, now):
    """Return the title of the first session starting at or after `now`.

    Returns None if there is no such session.
    """
    for session in sort_sessions(sessions):
        if session["start"] >= now:
            return session["title"]
    return None
