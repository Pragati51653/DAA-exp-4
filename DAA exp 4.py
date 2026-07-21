import heapq
import networkx as nx
import matplotlib.pyplot as plt


# ---------------- Dijkstra Algorithm ----------------
def dijkstra(graph, source):
    n = len(graph)
    dist = [float('inf')] * n
    prev = [None] * n

    dist[source] = 0

    pq = [(0, source)]
    visited = set()

    while pq:
        d, u = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(pq, (dist[v], v))

    return dist, prev


# ---------------- Reconstruct Path ----------------
def reconstruct_path(prev, source, target):
    path = []

    while target is not None:
        path.append(target)
        target = prev[target]

    path.reverse()

    if path and path[0] == source:
        return path

    return []


# ---------------- Draw Graph ----------------
def draw_graph(graph, prev):

    G = nx.DiGraph()

    # Add edges
    for u in graph:
        for v, w in graph[u]:
            G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=10)

    plt.figure(figsize=(8,6))

    # Draw all edges
    nx.draw_networkx_edges(
        G,
        pos,
        edge_color="gray",
        arrows=True,
        arrowsize=20
    )

    # Highlight shortest-path tree
    shortest_edges = []

    for vertex, parent in enumerate(prev):
        if parent is not None:
            shortest_edges.append((parent, vertex))

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=shortest_edges,
        edge_color="red",
        width=3,
        arrows=True,
        arrowsize=20
    )

    # Draw nodes
    nx.draw_networkx_nodes(
        G,
        pos,
        node_color="skyblue",
        node_size=700
    )

    # Draw node labels
    nx.draw_networkx_labels(
        G,
        pos,
        font_size=12,
        font_weight="bold"
    )

    # Draw edge weights
    edge_labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    plt.title("Dijkstra Shortest Path Graph")
    plt.axis("off")
    plt.show()


# ---------------- Main ----------------

graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: [(4, 3)],
    4: [(5, 2)],
    5: []
}

source = 0

dist, prev = dijkstra(graph, source)

print(f"\nShortest paths from vertex {source}\n")

print("{:<10}{:<10}{}".format("Vertex", "Distance", "Path"))
print("-" * 50)

for v in range(len(graph)):
    path = reconstruct_path(prev, source, v)
    path_str = " -> ".join(map(str, path)) if path else "No Path"

    d = dist[v] if dist[v] != float("inf") else "INF"

    print("{:<10}{:<10}{}".format(v, d, path_str))

# Display graph
draw_graph(graph, prev)