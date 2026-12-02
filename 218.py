



def check_code():
    a, b = map(int, input().split())
    s = input()

    dashs = 0
    position = 1

    for i in range(len(s)):
        
        if s[i] == "-":
            dashs += 1
            if dashs == 1:
                position += i
        
    if a + 1 == position and dashs == 1:
        print("Yes")
    else:
        print("No")

check_code()