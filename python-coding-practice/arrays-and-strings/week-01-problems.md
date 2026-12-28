# Coding practice: Week 1 (arrays and strings)

December 28, 2026. Three Python problems, 30 to 45 minutes each. No solutions in here on purpose: starter files are in this folder, and solutions will be added after review.

## Problem 1: Two Sum
Given a list of numbers and a target, return the indexes of the two numbers that add up to the target. Exactly one answer exists, and you cannot use the same element twice.

```python
def two_sum(nums, target):
    # your code here
    pass

print(two_sum([2, 7, 11, 15], 9))   # [0, 1]
print(two_sum([3, 2, 4], 6))        # [1, 2]
```

Hint if stuck: as you walk the list, remember what you have already seen and where.

## Problem 2: First Unique Character
Given a string, return the index of the first character that appears exactly once. Return -1 if there is none.

```python
def first_unique(s):
    # your code here
    pass

print(first_unique("aabbcdd"))  # 4 (the c)
print(first_unique("aabb"))     # -1
```

Hint if stuck: count first, then walk the string again in order.

## Problem 3: Duplicate Login IPs
Given a list of IP addresses from a login log, return True if any address appears more than once, otherwise False. This is the same pattern as checking a log for repeat visitors.

```python
def has_duplicate_ips(ips):
    # your code here
    pass

print(has_duplicate_ips(["10.0.0.1", "10.0.0.2", "10.0.0.1"]))  # True
print(has_duplicate_ips(["10.0.0.1", "10.0.0.2", "10.0.0.3"]))  # False
```

Hint if stuck: a set only keeps unique values. Compare sizes, or check membership as you go.

## After each problem: the 3 line summary
1. Pattern: what kind of problem was this?
2. Trick: what made it fast or simple?
3. Watch out: what edge case could break it?
