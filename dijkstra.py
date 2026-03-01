V = 9
INF = float('inf')

def min_distance(dist, visited):
    min_val = INF
    min_index = -1
    for v in range(V):
        if not visited[v] and dist[v] < min_val:
            min_val = dist[v]
            min_index = v
    return min_index


def dijkstra(graph, src):
    dist = [INF] * V
    visited = [False] * V

    dist[src] = 0

    for _ in range(V - 1):
        u = min_distance(dist, visited)
        visited[u] = True

        for v in range(V):
            if (not visited[v] and
                graph[u][v] != 0 and
                dist[u] + graph[u][v] < dist[v]):
                dist[v] = dist[u] + graph[u][v]

    with open("dijkstra_output.txt", "w") as file:
        print("Node \t Distance from Source")
        file.write("Node \t Distance from Source\n")

        for i in range(V):
            line = f"{i} \t {dist[i]}"
            print(line)
            file.write(line + "\n")

graph = [
    [0,4,0,0,0,0,0,8,0],
    [4,0,8,0,0,0,0,11,0],
    [0,8,0,7,0,4,0,0,2],
    [0,0,7,0,9,14,0,0,0],
    [0,0,0,9,0,10,0,0,0],
    [0,0,4,14,10,0,2,0,0],
    [0,0,0,0,0,2,0,1,6],
    [8,11,0,0,0,0,1,0,7],
    [0,0,2,0,0,0,6,7,0]
]

dijkstra(graph, 0)