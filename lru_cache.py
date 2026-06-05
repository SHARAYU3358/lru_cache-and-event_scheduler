"""
Problem 1: LRU Cache

Approach:
- Use a Hash Map for O(1) lookup.
- Use a Doubly Linked List to maintain usage order.
- Most Recently Used (MRU) items stay near the head.
- Least Recently Used (LRU) items stay near the tail.

Time Complexity:
- get()  -> O(1)
- put()  -> O(1)

Space Complexity:
- O(capacity)
"""


class Node:
    """
    Represents a node in the doubly linked list.
    Stores key-value pair and pointers to neighbors.
    """

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """
    LRU Cache implementation using:
    1. Hash Map
    2. Doubly Linked List
    """

    def __init__(self, capacity):
        self.capacity = capacity

        # Maps key -> node
        self.cache = {}

        # Dummy head and tail nodes
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        """
        Removes a node from the doubly linked list.
        O(1)
        """
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    def _insert_front(self, node):
        """
        Inserts node immediately after head.
        Marks it as Most Recently Used (MRU).
        O(1)
        """
        first_node = self.head.next

        self.head.next = node
        node.prev = self.head

        node.next = first_node
        first_node.prev = node

    def get(self, key):
        """
        Returns value if key exists.
        Marks node as recently used.

        Returns:
            value if found
            -1 otherwise
        """

        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Move node to front because it was accessed
        self._remove(node)
        self._insert_front(node)

        return node.value

    def put(self, key, value):
        """
        Inserts or updates key-value pair.

        If cache is full:
        - Remove least recently used item.
        """

        # Key already exists -> update value and move to front
        if key in self.cache:
            node = self.cache[key]

            node.value = value

            self._remove(node)
            self._insert_front(node)

            return

        # Cache full -> remove LRU node
        if len(self.cache) >= self.capacity:

            lru_node = self.tail.prev

            self._remove(lru_node)
            del self.cache[lru_node.key]

        # Insert new node
        new_node = Node(key, value)

        self.cache[key] = new_node
        self._insert_front(new_node)

    def display(self):
        """
        Displays cache from Most Recently Used
        to Least Recently Used.
        """

        current = self.head.next

        values = []

        while current != self.tail:
            values.append(f"{current.key}:{current.value}")
            current = current.next

        print("MRU -> LRU:", " -> ".join(values))


# =====================================================
# Demo / Test Cases
# =====================================================

if __name__ == "__main__":

    print("=== LRU Cache Demo ===")

    cache = LRUCache(3)

    print("\nStep 1: Add (1,100)")
    cache.put(1, 100)

    print("Step 2: Add (2,200)")
    cache.put(2, 200)

    print("Step 3: Add (3,300)")
    cache.put(3, 300)

    print("\nCurrent Cache:")
    cache.display()

    print("\nStep 4: Access key 1")
    print("Returned Value:", cache.get(1))

    print("\nCache After Accessing Key 1:")
    cache.display()

    print("\nStep 5: Add (4,400)")
    print("Cache is full.")
    print("Least Recently Used key should be removed.")

    cache.put(4, 400)

    print("\nCurrent Cache:")
    cache.display()

    print("\nTrying to access evicted key 2")
    print("Expected Output: -1")
    print("Actual Output:", cache.get(2))

    print("\nAccessing key 4")
    print("Expected Output: 400")
    print("Actual Output:", cache.get(4))

    print("\nFinal Cache State:")
    cache.display()