



def search_in_matrix():
    n, m = map(int, input().split())
    matrix = []

    for _ in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)

    x = int(input())
    found = False
    
    for i in matrix:
        for a in i:
            if a == x:
                found = True
                break

    print("will not take number" if found else "will take number")

search_in_matrix()