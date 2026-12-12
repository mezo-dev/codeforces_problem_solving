



def is_prime(num: int) -> str:
    if num <= 1:
        return "NO"
    if num == 2:
        return "YES"

    for n in range(2, int(num ** 0.5) + 1):
        if num % n == 0:
            return "NO"
    return "YES"
n = int(input())
print(is_prime(n))