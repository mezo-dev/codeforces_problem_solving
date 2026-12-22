




def knights() -> None:
    t = int(input())

    for _ in range(t):

        n = int(input())
        a = list(map(int, input().split()))

        print(max(max(a) - 1, a[0], a[1]))

knights()


