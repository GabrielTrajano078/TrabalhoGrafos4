from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path
from typing import Callable

from point import Point
from tour import Tour
from visualizer import save_visualization


def load_points(path: Path) -> tuple[tuple[float, float], list[Point]]:
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    cleaned = [line for line in lines if line and not line.startswith("#")]

    if any(line.upper().startswith("NODE_COORD_SECTION") for line in cleaned):
        return _load_tsplib(cleaned)

    return _load_plain_points(cleaned)


def _load_plain_points(lines: list[str]) -> tuple[tuple[float, float], list[Point]]:
    if not lines:
        raise ValueError("Arquivo de entrada vazio.")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("A primeira linha deve conter largura e altura.")

    width, height = map(float, header)
    points = [Point(*map(float, line.split())) for line in lines[1:]]
    return (width, height), points


def _load_tsplib(lines: list[str]) -> tuple[tuple[float, float], list[Point]]:
    in_section = False
    points: list[Point] = []

    for line in lines:
        upper = line.upper()
        if upper.startswith("NODE_COORD_SECTION"):
            in_section = True
            continue
        if upper == "EOF":
            break
        if not in_section:
            continue

        parts = line.split()
        if len(parts) < 3:
            continue

        _, x, y = parts[:3]
        points.append(Point(float(x), float(y)))

    if not points:
        raise ValueError("Nenhum ponto foi encontrado na secao NODE_COORD_SECTION.")

    width = max(point.x for point in points)
    height = max(point.y for point in points)
    return (width, height), points


def build_tour(
    points: list[Point],
    inserter: Callable[[Tour, Point], None],
    record_history: bool = False,
) -> tuple[Tour, list[str]]:
    tour = Tour()
    history: list[str] = []

    for step, point in enumerate(points, start=1):
        inserter(tour, point)
        if record_history:
            history.append(
                f"Passo {step:02d}: inserido {point} | comprimento = {tour.length():.4f}"
            )

    return tour, history


def format_reference(strategy: str, history: list[str], tour: Tour) -> str:
    lines = [
        f"Heuristica: {strategy}",
        "",
        "Historico de insercoes:",
        *history,
        "",
        f"Quantidade de pontos: {tour.size()}",
        f"Comprimento final: {tour.length():.4f}",
        "",
        "Circuito final:",
        tour.show(),
    ]
    return "\n".join(lines).strip() + "\n"


def main() -> None:
    parser = ArgumentParser(description="Trabalho pratico 4 - TSP por insercao.")
    parser.add_argument("input_file", type=Path, help="Arquivo de entrada.")
    parser.add_argument(
        "--no-open",
        action="store_true",
        help="Gera a visualizacao sem abrir automaticamente no navegador.",
    )
    parser.add_argument(
        "--no-visualize",
        action="store_true",
        help="Executa as heuristicas sem gerar a visualizacao.",
    )
    args = parser.parse_args()

    _, points = load_points(args.input_file)

    should_record_history = args.input_file.name == "tsp10.txt"
    nearest_tour, nearest_history = build_tour(
        points,
        lambda tour, point: tour.insertNearest(point),
        record_history=should_record_history,
    )
    smallest_tour, smallest_history = build_tour(
        points,
        lambda tour, point: tour.insertSmallest(point),
        record_history=should_record_history,
    )

    print(f"Arquivo: {args.input_file}")
    print(f"Numero de pontos: {len(points)}")
    print(f"Comprimento nearest insertion: {nearest_tour.length():.4f}")
    print(f"Comprimento smallest insertion: {smallest_tour.length():.4f}")

    if len(points) <= 20:
        print("\nCircuito final nearest insertion:")
        print(nearest_tour.show())
        print("\nCircuito final smallest insertion:")
        print(smallest_tour.show())

    if not args.no_visualize:
        output_path = Path("saida") / f"{args.input_file.stem}_visualizacao.html"
        rendered_path = save_visualization(
            points=points,
            nearest_tour=nearest_tour,
            smallest_tour=smallest_tour,
            output_path=output_path,
            auto_open=not args.no_open,
        )
        print(f"\nVisualizacao gerada em: {rendered_path}")

    if args.input_file.name == "tsp10.txt":
        nearest_output = Path("dados/tsp10-nearest.txt")
        smallest_output = Path("dados/tsp10-smallest.txt")
        nearest_output.write_text(
            format_reference("nearest insertion", nearest_history, nearest_tour),
            encoding="utf-8",
        )
        smallest_output.write_text(
            format_reference("smallest insertion", smallest_history, smallest_tour),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
