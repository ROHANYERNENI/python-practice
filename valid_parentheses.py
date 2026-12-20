"""Valid parentheses.

Given a string containing only (), [] and {}, decide whether every
opening bracket is closed by the same type, in the correct order.

Idea: push opening brackets onto a stack. A closing bracket must match
the most recent unmatched opener, otherwise the string is invalid.
Runs in O(n) time and O(n) space.
"""


def is_valid(s: str) -> bool:
    """Return True if the brackets in *s* are balanced and nested."""
    matching = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in matching:
            if not stack or stack.pop() != matching[char]:
                return False
        else:
            raise ValueError(f"unexpected character: {char!r}")

    return not stack


if __name__ == "__main__":
    assert is_valid("")
    assert is_valid("()")
    assert is_valid("()[]{}")
    assert is_valid("{[()]}")
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("(((")
    assert not is_valid(")")
    print("valid_parentheses: all tests passed")
