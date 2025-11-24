import heapq

def dijkstra(graph, start):
    فواصل = {گره: float('infinity') for گره in graph}
    فواصل[start] = 0
    بازدید_شده = set()

    صف_اولویت = [(0, start)]

    while صف_اولویت:
        فاصله_فعلی, گره_فعلی = heapq.heappop(صف_اولویت)

        if گره_فعلی in بازدید_شده:
            continue

        بازدید_شده.add(گره_فعلی)

        for همسایه, وزن in graph[گره_فعلی].items():
            فاصله = فاصله_فعلی + وزن

            if فاصله < فواصل[همسایه]:
                فواصل[همسایه] = فاصله
                heapq.heappush(صف_اولویت, (فاصله, همسایه))

    return فواصل

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

start_node = 'A'

result = dijkstra(graph, start_node)
print(f"Shortest distances from node {start_node}: {result}")
