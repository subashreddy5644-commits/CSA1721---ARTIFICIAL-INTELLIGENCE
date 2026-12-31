
g = {'A':{'B':1,'C':4}, 'B':{'D':2},
     'C':{'D':1}, 'D':{}}

h = {'A':3,'B':2,'C':1,'D':0}

open_list = [(3,'A')]
cost = {'A':0}

while open_list:
    open_list.sort()
    f,n = open_list.pop(0)

    if n == 'D':
        print("Goal reached, Cost:", cost[n])
        break

    for x,w in g[n].items():
        c = cost[n] + w
        if x not in cost or c < cost[x]:
            cost[x] = c
            open_list.append((c+h[x],x))
