



def query_system(string: str, query: list[str]) -> tuple[str, str | None]:

    cmd = query[0]

    if cmd in ("sort", "reverse", "substr"):
        l, r = sorted(map(int, query[1:]))
    elif cmd == "push_back":
        x = query[1]
    elif cmd == "print":
        pos = int(query[1])
    

    if cmd == "front":
        return string, string[0]
    
    elif cmd == "back":
        return string, string[-1]
    
    elif cmd == "pop_back":
        string = string[:-1] 
        return string, None
      
    elif cmd == "substr":
        return string, string[l -1 :r]

    elif cmd == "push_back":
        string += x
        return string, None
    
    elif cmd == "print":
        pos = int(query[1])
        return string, string[pos - 1]

    elif cmd == "reverse":
        updated = string[:l-1] + string[l-1:r][::-1] + string[r:]
        return updated, None
    
    elif cmd == "sort":
        updated = string[:l-1] + ''.join(sorted(string[l-1:r])) + string[r:]

        return updated, None
    
    return string, None



N, Q= map(int, input().split())
string = input()

for _ in range(Q):
    query = input().split()
    string, output = query_system(string, query)
    if output is not None:
        print(output)
