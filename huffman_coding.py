"""Huffman coding: build prefix codes from character frequencies.

Given a piece of text, count how often each character appears and
repeatedly merge the two least frequent nodes into a tree. Frequent
characters end up with short bit codes, rare ones with longer codes,
and no code is a prefix of another, so decoding is unambiguous.

Also provides encode/decode helpers to check the round trip.
"""

import heapq
import itertools
from collections import Counter


class Node:
    def __init__(self, char=None, left=None, right=None):
        self.char = char
        self.left = left
        self.right = right


def build_tree(text):
    counts = Counter(text)
    counter = itertools.count()
    heap = [(freq, next(counter), Node(char=ch)) for ch, freq in counts.items()]
    heapq.heapify(heap)
    if len(heap) == 1:
        # single distinct character still needs a code
        return Node(left=heap[0][2])
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        merged = Node(left=left, right=right)
        heapq.heappush(heap, (f1 + f2, next(counter), merged))
    return heap[0][2]


def build_codes(root):
    codes = {}

    def walk(node, prefix):
        if node.char is not None:
            codes[node.char] = prefix or "0"
            return
        if node.left is not None:
            walk(node.left, prefix + "0")
        if node.right is not None:
            walk(node.right, prefix + "1")

    walk(root, "")
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, root):
    out = []
    node = root
    for bit in bits:
        node = node.left if bit == "0" else node.right
        if node.char is not None:
            out.append(node.char)
            node = root
    return "".join(out)


if __name__ == "__main__":
    text = "huffman coding gives frequent letters shorter codes"
    root = build_tree(text)
    codes = build_codes(root)
    bits = encode(text, codes)

    assert decode(bits, root) == text
    assert len(bits) < len(text) * 8  # actually compresses vs plain bytes
    # prefix-free: no code starts with another code
    values = list(codes.values())
    for a in values:
        for b in values:
            if a is not b:
                assert not b.startswith(a)

    # edge cases
    single = build_tree("aaaa")
    assert decode(encode("aaaa", build_codes(single)), single) == "aaaa"
    two = build_tree("ababab")
    assert decode(encode("ababab", build_codes(two)), two) == "ababab"

    print("codes:", dict(sorted(codes.items())))
    print("original bits:", len(text) * 8, "encoded bits:", len(bits))
    print("all tests passed")
