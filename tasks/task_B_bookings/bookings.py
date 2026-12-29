"""Task B: Room bookings

A booking system shows when a meeting room is busy. Bookings are given
as (start, end) pairs in minutes after midnight. Overlapping or touching
bookings should be merged into one busy block.

The calendar view sometimes shows two busy blocks that overlap, or shows
a room as free although someone booked it.

Your job: find out what goes wrong and fix it.
Run test_bookings.py to check your solution.
"""


def busy_blocks(bookings):
    """Merge overlapping or touching bookings into busy blocks.

    Returns a list of (start, end) tuples, sorted by start time.
    """
    if not bookings:
        return []
    ordered = sorted(bookings, key=lambda b: b[1])
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return [tuple(block) for block in merged]
