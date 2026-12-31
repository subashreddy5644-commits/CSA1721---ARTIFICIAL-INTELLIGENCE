
from collections import deque

q = deque([(3,3,0,[])])
visited = set()
moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]

while q:
    m,c,b,path = q.popleft()

    if (m,c,b) == (0,0,1):
        print(path + [(m,c,b)])
        break

    if (m,c,b) in visited:
        continue
    visited.add((m,c,b))

    for x,y in moves:
        if b == 0:
            a,d = m-x,c-y
        else:
            a,d = m+x,c+y

        if 0 <= a <= 3 and 0 <= d <= 3:
            if (a == 0 or a >= d) and (a == 3 or 3-a >= 3-d):
                q.append((a,d,1-b,path+[(m,c,b)]))
