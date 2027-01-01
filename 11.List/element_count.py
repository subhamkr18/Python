def max_frequency(nums: list) -> int:
    freq = {}
    best = 0
    for item in nums:
        freq[item] = freq.get(item, 0) + 1
        if freq[item] > best:
            best = freq[item]
    return best

print(max_frequency([4, 4, 1, 2, 4, 2]))  # 3