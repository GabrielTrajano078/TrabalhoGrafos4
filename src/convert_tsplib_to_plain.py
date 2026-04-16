from __future__ import annotations

from pathlib import Path


def main() -> None:
    source = Path("dados/usa13509.tsplib.txt")
    target = Path("dados/usa13509.txt")

    points = []
    in_section = False

    for raw_line in source.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        upper = line.upper()

        if upper == "NODE_COORD_SECTION":
            in_section = True
            continue
        if upper == "EOF":
            break
        if not in_section or not line:
            continue

        parts = line.split()
        if len(parts) < 3:
            continue

        _, x, y = parts[:3]
        points.append((float(x), float(y)))

    if not points:
        raise ValueError("Nenhum ponto encontrado no arquivo TSPLIB.")

    width = max(x for x, _ in points)
    height = max(y for _, y in points)

    with target.open("w", encoding="utf-8") as output:
        output.write(f"{width:.3f} {height:.3f}\n")
        for x, y in points:
            output.write(f"{x:.3f} {y:.3f}\n")


if __name__ == "__main__":
    main()
