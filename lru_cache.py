"""LRU cache with O(1) get and put, built on OrderedDict.

Problem: Design a cache with a fixed capacity. `get(key)` returns the
value for a key or -1 if missing. `put(key, value)` inserts or updates
a key, evicting the least recently used entry when over capacity.

How it works: OrderedDict keeps keys in insertion order. On every access
we move the key to the end (most recently used), so the front of the
dict is always the least recently used entry — evicting it is a single
popitem(last=False). All operations are O(1).
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # mark as most recently used
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # evict least recently used


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10          # key 1 now most recently used
    cache.put(3, 30)                   # evicts key 2 (least recently used)
    assert cache.get(2) == -1
    cache.put(4, 40)                   # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 30
    assert cache.get(4) == 40

    # updating an existing key refreshes its recency and value
    cache.put(3, 33)
    cache.put(5, 50)                   # evicts key 4, not key 3
    assert cache.get(4) == -1
    assert cache.get(3) == 33

    print("LRU cache demo passed: eviction order and updates are correct.")
