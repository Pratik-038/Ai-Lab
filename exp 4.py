from collections import deque

# State = (rod of disk 1, rod of disk 2, rod of disk 3) | 0=A, 1=B, 2=C
start = (0, 0, 0)
goal  = (2, 2, 2)

q = deque([start])
visited = {start: None}

while q:
    s = q.popleft()
    if s == goal:
        break

    for i in range(3):          # Disk i (0=smallest, 2=largest)
        for j in range(3):      # Target rod j
            if s[i] == j or any(s[k] == s[i] or s[k] == j for k in range(i)):
                continue

            t = list(s)
            t[i] = j
            t = tuple(t)

            if t not in visited:
                visited[t] = s
                q.append(t)

path = []
while s is not None:
    path.append(s)
    s = visited[s]

for state in path[::-1]:
    print(state)
print("Total Moves:", len(path) - 1)