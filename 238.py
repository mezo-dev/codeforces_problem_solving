



def is_power(n: int) -> str:
    if n < 1:
        return "NO"
    
    result = 1

    while result < n:
        result *= 2

        if result == n:
            return "YES"
        
    return "NO"

n = int(input())
print(is_power(n))
