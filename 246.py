

def binary_search(arr, target):
    low, high = 0, len(arr) 

    while low < high:
        mid = (low + high) // 2
        if arr[mid] <= target:
            low = mid + 1
        else:
            high = mid 

    return low


def shop_drink() -> int:
    num_of_shops = int(input())
    prices = sorted(map(int, input().split()))

    days = int(input())

    for _ in range(days):
        m_coin = int(input())
        print(binary_search(prices, m_coin))     


shop_drink()


