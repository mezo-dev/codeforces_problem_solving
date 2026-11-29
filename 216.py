




def three_piles(a: int, b: int, c: int ) -> str:

    piles = sorted([a, b, c])
    
    if piles[1] - piles[0] == 1 and piles[2] - piles[1] == 1:
        print("Yes")
    else:
        print("No")



t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    three_piles(a,b,c)