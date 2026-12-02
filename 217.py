



def search_in_4D() -> int:
    id = int(input())

    row = id // 4
    position = id % 4

    if row % 2 == 0:
        column = position
    else:
        column = 3 - position
       
    return row, column


print(*search_in_4D())