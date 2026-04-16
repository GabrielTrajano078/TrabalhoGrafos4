from __future__ import annotations

from pathlib import Path
from math import inf

from main import build_tour, format_reference, load_points
from point import Point


def _popcount(value: int) -> int:
    return bin(value).count("1")


def solve_optimal(points: list[Point]) -> tuple[list[int], float]:
    n = len(points)
    if n == 0:
        return [], 0.0
    if n == 1:
        return [0], 0.0

    dist = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            dist[i][j] = points[i].distance_to(points[j])

    dp: dict[tuple[int, int], float] = {}
    parent: dict[tuple[int, int], int] = {}

    for city in range(1, n):
        mask = (1 << 0) | (1 << city)
        dp[(mask, city)] = dist[0][city]
        parent[(mask, city)] = 0

    for subset_size in range(3, n + 1):
        for mask in range(1 << n):
            if mask & 1 == 0 or _popcount(mask) != subset_size:
                continue
            for last in range(1, n):
                if mask & (1 << last) == 0:
                    continue

                prev_mask = mask ^ (1 << last)
                best_cost = inf
                best_prev = -1

                for prev in range(1, n):
                    if prev == last or prev_mask & (1 << prev) == 0:
                        continue
                    candidate = dp[(prev_mask, prev)] + dist[prev][last]
                    if candidate < best_cost:
                        best_cost = candidate
                        best_prev = prev

                if best_prev != -1:
                    dp[(mask, last)] = best_cost
                    parent[(mask, last)] = best_prev

    full_mask = (1 << n) - 1
    best_last = min(range(1, n), key=lambda city: dp[(full_mask, city)] + dist[city][0])
    best_length = dp[(full_mask, best_last)] + dist[best_last][0]

    route = [0]
    mask = full_mask
    last = best_last
    reversed_path = [last]

    while last != 0:
        previous = parent[(mask, last)]
        if previous == 0:
            break
        reversed_path.append(previous)
        mask ^= 1 << last
        last = previous

    route.extend(reversed(reversed_path))
    return route, best_length


def write_optimal_reference(points: list[Point], output_file: Path) -> None:
    order, best_length = solve_optimal(points)
    ordered_points = [points[index] for index in order]
    lines = [
        "Heuristica: optimal (Held-Karp para a instancia pequena)",
        "",
        f"Quantidade de pontos: {len(points)}",
        f"Comprimento final: {best_length:.4f}",
        "",
        "Circuito final:",
        *[str(point) for point in ordered_points],
    ]
    output_file.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


def main() -> None:
    input_file = Path("dados/tsp10.txt")
    _, points = load_points(input_file)

    nearest_tour, nearest_history = build_tour(
        points,
        lambda tour, point: tour.insertNearest(point),
        record_history=True,
    )
    smallest_tour, smallest_history = build_tour(
        points,
        lambda tour, point: tour.insertSmallest(point),
        record_history=True,
    )

    Path("dados/tsp10-nearest.txt").write_text(
        format_reference("nearest insertion", nearest_history, nearest_tour),
        encoding="utf-8",
    )
    Path("dados/tsp10-smallest.txt").write_text(
        format_reference("smallest insertion", smallest_history, smallest_tour),
        encoding="utf-8",
    )
    write_optimal_reference(points, Path("dados/tsp10-optimal.txt"))


if __name__ == "__main__":
    main()
