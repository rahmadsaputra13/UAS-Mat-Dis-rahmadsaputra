"""Algoritma Dijkstra untuk jaringan fasilitas kampus sintetis."""


def dijkstra(graph, start):
    """Hitung jarak terpendek; bobot harus nonnegatif.

    Mengembalikan (jarak, pendahulu, tabel_iterasi).
    """
    if start not in graph:
        raise ValueError("Simpul awal tidak ada dalam graf.")
    for node, neighbors in graph.items():
        for neighbor, weight in neighbors.items():
            if neighbor not in graph:
                raise ValueError(f"Simpul tujuan {neighbor} tidak terdaftar.")
            if weight < 0:
                raise ValueError("Dijkstra tidak menerima bobot negatif.")

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    previous["__source__"] = start
    visited = set()
    distances[start] = 0
    iterations = []

    while len(visited) < len(graph):
        candidates = [
            node for node in graph
            if node not in visited and distances[node] < float("inf")
        ]
        if not candidates:
            break
        current = min(candidates, key=lambda node: distances[node])
        visited.add(current)

        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                candidate = distances[current] + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    previous[neighbor] = current

        iterations.append({
            "simpul_dipilih": current,
            "jarak_sementara": dict(distances),
            "simpul_tetap": sorted(visited)
        })

    return distances, previous, iterations


def reconstruct_path(previous, target):
    """Susun jalur dari sumber ke target; [] jika target tak terjangkau."""
    if target not in previous or target == "__source__":
        raise ValueError("Simpul tujuan tidak dikenal.")
    if previous[target] is None:
        return [target] if target == previous.get("__source__") else []

    path = [target]
    current = previous[target]
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path


def campus_graph():
    """Data sintetis: jarak antar-fasilitas dalam puluhan meter."""
    edges = [
        ("A", "B", 4), ("A", "C", 2), ("B", "C", 1),
        ("B", "D", 5), ("C", "D", 8), ("C", "E", 10),
        ("D", "E", 2), ("D", "F", 6), ("E", "F", 3),
        ("E", "G", 5), ("F", "G", 1), ("G", "H", 2),
        ("F", "H", 7)
    ]
    graph = {name: {} for name in "ABCDEFGH"}
    for left, right, weight in edges:
        graph[left][right] = weight
        graph[right][left] = weight
    return graph


if __name__ == "__main__":
    graph = campus_graph()
    distances, previous, iterations = dijkstra(graph, "A")
    print("Dijkstra: sumber A")
    print("Iterasi | Tetap | Jarak sementara A-H")
    for number, row in enumerate(iterations, 1):
        values = [
            "∞" if row["jarak_sementara"][n] == float("inf")
            else str(row["jarak_sementara"][n])
            for n in "ABCDEFGH"
        ]
        print(f"{number:>7} | {','.join(row['simpul_tetap']):<5} | "
              + " ".join(values))
    print("\nJarak dan jalur akhir:")
    for node in "ABCDEFGH":
        path = reconstruct_path(previous, node)
        print(f"A ke {node}: {distances[node]} | {' -> '.join(path)}")
