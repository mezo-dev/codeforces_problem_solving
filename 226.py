



def conversion(s: str) -> str:

    new_s = ""

    for i in range(len(s)):

        if s[i] == ",":
            new_s += " "

        elif s[i].isupper():
            new_s += s[i].lower()

        elif s[i].islower():
            new_s += s[i].upper()

        else:
            new_s += s[i]

    return new_s

s = input()
print(conversion(s))