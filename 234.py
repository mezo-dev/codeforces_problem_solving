


def sort_str(data):
    if len(data) <= 1:
        return data
    
    pivot = data[len(data) // 2] # m-idx

    right = "".join(i for i in data if i < pivot)
    middel = "".join(x for x in data if x == pivot)
    left = "".join(y for y in data if y > pivot)

    return sort_str(right) + middel + sort_str(left)

n = int(input())
string = input()
print(sort_str(string))