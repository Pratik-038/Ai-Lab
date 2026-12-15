import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal  = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def h(s):
    return sum(abs((i-1)//3 - s.index(i)//3) + abs((i-1)%3 - s.index(i)%3) for i in range(1, 9))

pq = [(h(start), 0, start, [])]
visited = set()

while pq:
    f, g, state, path = heapq.heappop(pq)

    if state == goal:
        for p in path + [state]:
            print(p[:3], "\n", p[3:6], "\n", p[6:], "\n")
        print("Total Moves:", g)
        break

    if state in visited:
        continue
    visited.add(state)

    z = state.index(0)
    for n in (z-3, z+3, z-1, z+1):
        if 0 <= n < 9 and abs(n//3 - z//3) + abs(n%3 - z%3) == 1:
            s = list(state)
            s[z], s[n] = s[n], s[z]
            s = tuple(s)
            if s not in visited:
                heapq.heappush(pq, (g + 1 + h(s), g + 1, s, path + [state]))
