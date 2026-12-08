
from collections import deque


def string_score(s: str) -> int:
    total_score = 0
    characters = deque(s)

    while characters:
        current = characters.popleft()

        if current == "V":
            total_score += 5

        elif current == "W":
            total_score += 2

        elif current == "X":
            if characters:
                characters.popleft()

        elif current == "Y":
            if characters:
                next_char = characters.popleft()
                characters.append(next_char)

        elif current == "Z":
            if characters:
                next_char = characters[0]

                if next_char == "V":
                    total_score //= 5
                    characters.popleft()

                elif next_char == "W":
                    total_score //= 2
                    characters.popleft()

    return total_score


n = int(input())
s = input().strip().upper()

print(string_score(s))
