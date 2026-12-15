def dfs(state , visited, path):
    x,y = state
    if x == 2:
        return path+[state]
    visited.add(state)
    amount1 = min(x,3-y)
    amount2 = min(y,4-x)

    next_states = [
        (4,y),
        (x,3),
        (0,y),
        (x,0),
        (x-amount1 , y+amount1),
        (x+amount2 , y-amount2)
    ]

    for next_state in next_states:
        if next_state not in visited:
            result = dfs(next_state , visited , path+[state])
            if result:
              return result
    return none

start = (0,0)
visited = set()

solution = dfs(start ,visited , [])
print("soln for fill jug")

for state in solution:
    print(state)
