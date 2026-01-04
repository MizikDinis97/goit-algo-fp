import heapq
import math


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів
    у зваженому графі (безвід’ємні ваги), з використанням бінарної купи.
    """
    # Ініціалізація відстаней і попередників
    dist = {v: math.inf for v in graph}
    dist[start] = 0
    prev = {v: None for v in graph}

    # Бінарна купа черга з пріоритетом поточна відстань, вершина
    heap = [(0, start)]
    heapq.heapify(heap)

    while heap:
        current_dist, u = heapq.heappop(heap)

        # Якщо ми дістаємо застарілий запис — пропускаємо
        if current_dist > dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


def reconstruct_path(prev, start, target):
    """
    Відновлення шляху від start до target за масивом попередників prev.
    """
    if prev[target] is None and start != target:
        # Немає шляху
        return None

    path = []
    current = target
    while current is not None:
        path.append(current)
        current = prev[current]
    path.reverse()
    return path


def main():
    # Приклад графа орієнтований
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 5), ('D', 10)],
        'C': [('E', 3)],
        'D': [],
        'E': [('D', 4)]
    }

    start = 'A'
    dist, prev = dijkstra(graph, start)

    print(f"Найкоротші відстані від вершини {start}:")
    for v in graph:
        print(f"{start} -> {v}: {dist[v]}")

    print("\nПриклад відновлення шляху:")
    target = 'D'
    path = reconstruct_path(prev, start, target)
    if path is None:
        print(f"Шлях від {start} до {target} не існує")
    else:
        print(f"Шлях {start} -> {target}: {' -> '.join(path)}")
        print(f"Довжина шляху: {dist[target]}")


if __name__ == "__main__":
    main()
