
'''from collections import deque

graph = {
    1: [2, 7],
    2: [1, 3, 6],
    3: [2, 4, 5],
    4: [3],
    5: [3],
    6: [2],
    7: [1, 9, 8, 10],
    8: [7],
    9: [7],
    10: [7]
}

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    return visited

print("BFS:", bfs(1))'''

graph = {
    1: [2, 7],
    2: [1, 3, 6],
    3: [2, 4, 5],
    4: [3],
    5: [3],
    6: [2],
    7: [1, 9, 8, 10],
    8: [7],
    9: [7],
    10: [7]
}

def dfs(node, visited=None):
    if visited is None:
        visited = []

    visited.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(neighbour, visited)

    return visited

print("DFS:", dfs(1))

