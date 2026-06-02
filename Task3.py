import heapq


def dijkstra(graph, start):
    # Ініціалізуємо відстані до всіх вершин як нескінченність
    distances = {vertex: float("infinity") for vertex in graph}
    # Відстань від початкової вершини до самої себе дорівнює 0
    distances[start] = 0

    # Бінарна купа (min-heap) для зберігання вершин, які потрібно обробити.
    # Зберігаємо у форматі кортежу (поточна_відстань, вершина)
    priority_queue = [(0, start)]

    # Словник для відстеження найкоротшого шляху (попередніх вершин) - опціонально
    previous_vertices = {vertex: None for vertex in graph}

    while priority_queue:
        # Витягуємо вершину з найменшою поточною відстанню
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # Якщо витягнута з купи відстань більша за вже знайдену найменшу відстань,
        # ігноруємо її
        if current_distance > distances[current_vertex]:
            continue

        # Перевіряємо всіх сусідів поточної вершини
        for neighbor, weight in graph[current_vertex].items():
            # Обчислюємо нову можливу відстань до сусіда
            distance = current_distance + weight

            # Якщо знайдено коротший шлях, оновлюємо дані
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_vertices[neighbor] = current_vertex
                # Додаємо оновлену інформацію в бінарну купу
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous_vertices


def reconstruct_path(previous_vertices, start, target):
    """Допоміжна функція для відновлення маршруту до конкретної вершини"""
    path = []
    current_vertex = target
    while current_vertex is not None:
        path.append(current_vertex)
        current_vertex = previous_vertices[current_vertex]
    path.reverse()

    # Перевірка, чи існує шлях
    if path[0] == start:
        return path
    return []


if __name__ == "__main__":
    # Створюємо
    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"A": 4, "D": 3, "E": 2},
        "C": {"A": 2, "B": 1, "D": 5},
        "D": {"B": 3, "C": 5, "E": 1},
        "E": {"B": 2, "D": 1},
    }

    start_node = "A"

    # Виконуємо алгоритм
    shortest_distances, prev_nodes = dijkstra(graph, start_node)

    # Виводимо результати
    print(f"Найкоротші відстані від вершини '{start_node}':")
    print("-" * 40)
    for node, distance in shortest_distances.items():
        if distance == float("infinity"):
            print(f"До вершини {node}: Шляху не існує")
        else:
            path = reconstruct_path(prev_nodes, start_node, node)
            path_str = " -> ".join(path)
            print(f"До вершини {node}: відстань = {distance}\t(Шлях: {path_str})")
