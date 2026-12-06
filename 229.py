


def palindrome(s: str) -> str:
    return True if s == s[::-1] else False


s = input()
if palindrome(s):
    print("YES")
else:
    print("NO")
