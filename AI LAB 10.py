
graph = {'A':['B','C'], 'B':['A','C'],
         'C':['A','B']}

colors = ['Red','Green','Blue']
result = {}

for node in graph:
    for color in colors:
        if all(result.get(n) != color for n in graph[node]):
            result[node] = color
            break

print(result)
