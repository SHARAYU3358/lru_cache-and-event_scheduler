# Data Structures & Systems Design Assessment

## Overview

This submission contains solutions for the following problems:

1. **LRU Cache Implementation**
2. **Event Scheduler**

The focus of these solutions is on selecting appropriate data structures, achieving the required time complexity constraints, and providing clear, maintainable code.

---

# Project Structure

```text
project/
│
├── lru_cache.py
├── test_lru_cache.py
│
├── event_scheduler.py
├── test_event_scheduler.py
│
└── README.md
```

---

# Problem 1: LRU Cache

## Objective

Implement a Least Recently Used (LRU) Cache supporting the following operations:

* `get(key)`
* `put(key, value)`

Requirements:

* Both operations must run in **O(1)** time complexity.
* The cache must have a fixed capacity.
* When capacity is exceeded, the least recently used item must be removed.

---

## Approach

To achieve constant-time performance, the solution combines:

### 1. Hash Map (Dictionary)

The hash map stores:

```text
key -> node reference
```

This allows direct access to cache entries without searching through the cache.

### 2. Doubly Linked List

The linked list maintains usage order:

```text
Most Recently Used <-----> Least Recently Used
```

Whenever a key is accessed or updated, it is moved to the front of the list.

When the cache reaches capacity, the node at the end of the list represents the least recently used item and can be removed in constant time.

---

## Why This Design?

A hash map alone provides fast lookups but cannot efficiently track usage order.

A linked list alone maintains order but cannot efficiently locate specific keys.

Combining the two data structures allows:

* O(1) lookup
* O(1) insertion
* O(1) deletion
* O(1) eviction

This is the standard industry approach for implementing an LRU cache.

---

## Complexity Analysis

| Operation | Time Complexity |
| --------- | --------------- |
| get()     | O(1)            |
| put()     | O(1)            |

Space Complexity:

```text
O(capacity)
```

---

# Problem 2: Event Scheduler

## Objective

Implement the following functions:

### can_attend_all(events)

Returns:

```python
True
```

if a person can attend all events without overlap.

Returns:

```python
False
```

if any overlap exists.

---

### min_rooms_required(events)

Returns the minimum number of meeting rooms required to schedule all events.

Adjacent meetings are allowed:

```python
(9,10)
(10,11)
```

These are not considered overlapping.

---

## Approach

### Part 1: can_attend_all(events)

Events are first sorted by start time.

After sorting, only neighboring events need to be compared.

If:

```text
current_start < previous_end
```

an overlap exists.

Otherwise, all meetings can be attended.

---

### Part 2: min_rooms_required(events)

A Min Heap (Priority Queue) is used to track room availability.

The heap stores the end times of currently active meetings.

For each meeting:

1. Check the earliest room to become available.
2. If the room is free before the meeting starts, reuse it.
3. Otherwise allocate a new room.

The maximum number of simultaneously occupied rooms represents the minimum number of rooms required.

---

## Why This Design?

A brute-force solution would compare every meeting against every other meeting, resulting in:

```text
O(n²)
```

Using sorting and a min heap reduces the complexity to:

```text
O(n log n)
```

which scales significantly better for large datasets.

---

## Complexity Analysis

### can_attend_all()

| Operation | Complexity |
| --------- | ---------- |
| Sorting   | O(n log n) |
| Scan      | O(n)       |
| Total     | O(n log n) |

Space Complexity:

```text
O(1)
```

(ignoring sorting implementation details)

---

### min_rooms_required()

| Operation       | Complexity |
| --------------- | ---------- |
| Sorting         | O(n log n) |
| Heap Operations | O(n log n) |
| Total           | O(n log n) |

Space Complexity:

```text
O(n)
```

---

# Running the Tests

## Run LRU Cache Tests

```bash
python test_lru_cache.py
```

Expected Output:

```text
All LRU Cache tests passed!
```

---

## Run Event Scheduler Tests

```bash
python test_event_scheduler.py
```

Expected Output:

```text
All Event Scheduler tests passed!
```

---

# Future Improvements

## LRU Cache

### Thread Safety

To support concurrent access:

* Introduce synchronization using locks.
* Protect updates to both the hash map and linked list.
* Consider read-write locks or segmented caches for higher throughput systems.

---

## Event Scheduler

### Room Assignment

Instead of returning only the number of rooms required, the scheduler can be extended to assign specific room identifiers:

```text
Room A
Room B
Room C
```

This can be achieved by storing:

```python
(end_time, room_id)
```

inside the heap and reusing available rooms when meetings end.

The overall complexity remains:

```text
O(n log n)
```

---

# Conclusion

These solutions were designed to prioritize:

* Correctness
* Efficiency
* Readability
* Scalability

The selected data structures and algorithms satisfy all problem constraints while maintaining optimal time complexity for the required operations.
