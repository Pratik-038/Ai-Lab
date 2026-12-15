from collections import deque
grid = [
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,1,0],
    [1,0,0,0,0],
    [0,0,0,1,0]
]

start = (0,0)
goal = (4,4)

queue = deque([start])
visited = {start : None}

while queue:
    current = queue.popleft()
    if current == goal:
        break
    row , col = current
    
    moves = [
        (row , col+1),
        (row+1, col),
        (row, col-1),
        (row-1, col)
    ]

    for r,c in moves:
        if (0<=r<5 and 0<= c < 5 and grid[r][c]==0 and (r,c) not in visited):
            visited[(r,c)] = current
            queue.append((r,c))
        
if goal in visited:
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = visited[current]

    path.reverse()

    print("shortest path :")
    for position in path:
        print(position)

    print("steps :" , len(path)-1)

else:
    print("path not found")