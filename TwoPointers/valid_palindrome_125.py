# Time complexity O(n)
# Space complexity O(1)

def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].lower().isalnum():
            left += 1
        elif not s[right].lower().isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True

print(is_palindrome(''))
print(is_palindrome('A man, a plan, a canal: Panama'))
print(is_palindrome('race a car'))