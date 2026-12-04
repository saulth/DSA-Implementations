# Time complexity O(n)
# Space complexity O(k) k: unique letters in longest substring

def length_longest_substring(s: str) -> int:
    seen = set()

    left = max_len = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, len(seen))

    return max_len

print(length_longest_substring("abcabcbb"))
print(length_longest_substring("bbbbb"))
print(length_longest_substring("pwwkew"))