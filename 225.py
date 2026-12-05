

def count_str_numbers(s: str) -> int:    
    count = 0
    for i in s:
        count += int(i)
    
    return count

s = input()
print(count_str_numbers(s))