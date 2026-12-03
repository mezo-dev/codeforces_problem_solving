def permutation_with_arr():
    n = int(input())

    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    counts = {}

    for x in a:
        counts[x] = counts.get(x, 0) + 1

    for x in b:
        if x not in counts:
            print("No")
            return

        counts[x] -= 1

        if counts[x] < 0:
            print("No")
            return

    print("Yes" if all(v == 0 for v in counts.values()) else "No")


permutation_with_arr()