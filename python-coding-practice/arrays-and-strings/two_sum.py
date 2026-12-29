# Pattern: hash map lookup
# Trick: store each number after checking for its partner
# Edge case: duplicates, like [3, 3], still work because the first 3 is stored before the second is checked


def two_sum(nums, target):
    seen = {}

    for index, number in enumerate(nums):
        needed = target - number

        if needed in seen:
            return [seen[needed], index]

        seen[number] = index

    return []


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
    print(two_sum([3, 2, 4], 6))  # [1, 2]
    print(two_sum([3, 3], 6))  # [0, 1]
