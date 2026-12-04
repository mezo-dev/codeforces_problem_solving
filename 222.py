



def front_end_arr():
    n = int(input())
    arr = list(map(int, input().split()))

    new_arr = []

    front, end = 0, len(arr) - 1
    while front <= end:
            
        new_arr.append(arr[front])
        front += 1

        if front <= end:
            new_arr.append(arr[end])
            end -= 1
    return new_arr


print(*front_end_arr())





