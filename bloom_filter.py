"""Bloom filter: a space-efficient probabilistic set.

A Bloom filter stores items as bits set by k hash functions. Checking
membership can give false positives (saying an item might be present
when it was never added) but never false negatives: if any of the k
bits is unset, the item is definitely absent.

This implementation derives k positions from two base hashes using
double hashing: h_i(x) = h1(x) + i * h2(x), taken modulo the bit count.
"""

import hashlib


class BloomFilter:
    def __init__(self, num_bits=1024, num_hashes=7):
        if num_bits <= 0 or num_hashes <= 0:
            raise ValueError("num_bits and num_hashes must be positive")
        self.num_bits = num_bits
        self.num_hashes = num_hashes
        self.bits = bytearray((num_bits + 7) // 8)
        self.count = 0

    def _positions(self, item):
        digest = hashlib.sha256(repr(item).encode()).digest()
        h1 = int.from_bytes(digest[:8], "big")
        h2 = int.from_bytes(digest[8:16], "big") or 1
        for i in range(self.num_hashes):
            yield (h1 + i * h2) % self.num_bits

    def add(self, item):
        for pos in self._positions(item):
            self.bits[pos // 8] |= 1 << (pos % 8)
        self.count += 1

    def __contains__(self, item):
        return all(
            self.bits[pos // 8] & (1 << (pos % 8))
            for pos in self._positions(item)
        )


if __name__ == "__main__":
    bf = BloomFilter(num_bits=2048, num_hashes=7)
    words = ["apple", "banana", "cherry", "date", "elderberry"]
    for word in words:
        bf.add(word)

    # No false negatives: everything added must be found.
    for word in words:
        assert word in bf

    # With a roomy filter, unseen items are almost surely absent;
    # check a batch and require the false-positive count to stay tiny.
    unseen = [f"word-{i}" for i in range(500)]
    false_positives = sum(1 for w in unseen if w in bf)
    assert false_positives <= 2, false_positives

    # Numbers work too, and a fresh filter contains nothing.
    assert 42 not in BloomFilter()
    bf.add(42)
    assert 42 in bf

    print("bloom_filter: all checks passed")
