
graph = {'A':['B','C'], 'B':['D','E'],
         'C':['F'], 'D':[], 'E':[], 'F':[]}

def dfs(n, visited):
    if n not in visited:
        print(n, end=" ")
        visited.add(n)

        for x in graph[n]:
            dfs(x, visited)

dfs('A', set())
