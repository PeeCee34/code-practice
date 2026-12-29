# Pattern: frequency counting with a hash map
# Trick: count every character first, then scan again for the first count of 1
# Edge case: if every character repeats, return -1


def first_unique(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    print(first_unique("aabbcdd"))  # 4 (the c)
    print(first_unique("aabb"))  # -1
