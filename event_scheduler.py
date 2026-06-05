"""
Problem 2: Event Scheduler

Functions:
1. can_attend_all(events)
2. min_rooms_required(events)

-----------------------------------------------------------
Approach:

1. can_attend_all(events)
   - Sort all events by start time.
   - Compare each event with the previous one.
   - If an event starts before the previous event ends,
     an overlap exists and a person cannot attend all events.

2. min_rooms_required(events)
   - Sort all events by start time.
   - Use a Min Heap (Priority Queue) to track meeting end times.
   - The smallest end time is always at the top of the heap.
   - If a room becomes available before the next meeting starts,
     reuse that room.
   - Otherwise allocate a new room.

-----------------------------------------------------------
Time Complexity:

can_attend_all()
- Sorting: O(n log n)
- Traversal: O(n)
- Total: O(n log n)

min_rooms_required()
- Sorting: O(n log n)
- Heap Operations: O(n log n)
- Total: O(n log n)

-----------------------------------------------------------
Space Complexity:

can_attend_all()
- O(1) extra space (excluding sorting)

min_rooms_required()
- O(n) for heap storage
"""

import heapq


def can_attend_all(events):
    """
    Returns True if a person can attend all meetings.

    Adjacent meetings are allowed:
    (9,10) and (10,11) are NOT overlapping.
    """

    if not events:
        return True

    # Sort events based on start time
    events.sort(key=lambda event: event[0])

    # Compare consecutive events
    for i in range(1, len(events)):

        previous_end = events[i - 1][1]
        current_start = events[i][0]

        # Overlap detected
        if current_start < previous_end:
            return False

    return True


def min_rooms_required(events):
    """
    Returns the minimum number of meeting rooms required.

    Uses a Min Heap:
    - Heap stores active meeting end times.
    - Earliest ending meeting is always on top.
    """

    if not events:
        return 0

    # Sort meetings by start time
    events.sort(key=lambda event: event[0])

    # Min Heap to store meeting end times
    min_heap = []

    # First meeting occupies first room
    heapq.heappush(min_heap, events[0][1])

    # Process remaining meetings
    for start, end in events[1:]:

        # If earliest room is free, reuse it
        if start >= min_heap[0]:
            heapq.heappop(min_heap)

        # Allocate room (new or reused)
        heapq.heappush(min_heap, end)

    return len(min_heap)


# =====================================================
# Demo / Test Cases
# =====================================================

if __name__ == "__main__":

    print("========== Event Scheduler Demo ==========")

    # -------------------------------------------------
    # Test Case 1
    # -------------------------------------------------

    events_1 = [
        (9, 10),
        (10, 11),
        (11, 12)
    ]

    print("\nTest Case 1")
    print("Events:", events_1)

    print(
        "Can Attend All Meetings?:",
        can_attend_all(events_1.copy())
    )

    print(
        "Minimum Rooms Required:",
        min_rooms_required(events_1.copy())
    )

    # -------------------------------------------------
    # Test Case 2
    # -------------------------------------------------

    events_2 = [
        (9, 11),
        (10, 12),
        (11, 13)
    ]

    print("\n------------------------------------------")
    print("Test Case 2")
    print("Events:", events_2)

    print(
        "Can Attend All Meetings?:",
        can_attend_all(events_2.copy())
    )

    print(
        "Minimum Rooms Required:",
        min_rooms_required(events_2.copy())
    )

    # -------------------------------------------------
    # Test Case 3
    # -------------------------------------------------

    events_3 = [
        (9, 12),
        (10, 11),
        (10, 13)
    ]

    print("\n------------------------------------------")
    print("Test Case 3")
    print("Events:", events_3)

    print(
        "Can Attend All Meetings?:",
        can_attend_all(events_3.copy())
    )

    print(
        "Minimum Rooms Required:",
        min_rooms_required(events_3.copy())
    )

    # -------------------------------------------------
    # Test Case 4
    # -------------------------------------------------

    events_4 = [
        (9, 10),
        (9, 10),
        (9, 10),
        (9, 10)
    ]

    print("\n------------------------------------------")
    print("Test Case 4")
    print("Events:", events_4)

    print(
        "Can Attend All Meetings?:",
        can_attend_all(events_4.copy())
    )

    print(
        "Minimum Rooms Required:",
        min_rooms_required(events_4.copy())
    )