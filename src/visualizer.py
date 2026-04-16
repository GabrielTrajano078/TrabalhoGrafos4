from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Iterable
import webbrowser

from point import Point
from tour import Tour


def _scaled_points(
    points: Iterable[Point],
    width: int,
    height: int,
    padding: int,
) -> dict[Point, tuple[float, float]]:
    points_list = list(points)
    min_x = min(point.x for point in points_list)
    max_x = max(point.x for point in points_list)
    min_y = min(point.y for point in points_list)
    max_y = max(point.y for point in points_list)

    span_x = max(max_x - min_x, 1.0)
    span_y = max(max_y - min_y, 1.0)
    scale_x = (width - 2 * padding) / span_x
    scale_y = (height - 2 * padding) / span_y
    scale = min(scale_x, scale_y)

    scaled: dict[Point, tuple[float, float]] = {}
    for point in points_list:
        x = padding + (point.x - min_x) * scale
        y = height - padding - (point.y - min_y) * scale
        scaled[point] = (x, y)

    return scaled


def _polyline(tour: Tour, scaled_points: dict[Point, tuple[float, float]]) -> str:
    ordered = tour.to_list()
    if not ordered:
        return ""

    cycle = ordered + [ordered[0]]
    return " ".join(
        f"{scaled_points[point][0]:.2f},{scaled_points[point][1]:.2f}" for point in cycle
    )


def save_visualization(
    points: list[Point],
    nearest_tour: Tour,
    smallest_tour: Tour,
    output_path: Path,
    auto_open: bool = True,
) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    width = 1200
    height = 860
    padding = 40
    scaled_points = _scaled_points(points, width, height, padding)

    nearest_polyline = _polyline(nearest_tour, scaled_points)
    smallest_polyline = _polyline(smallest_tour, scaled_points)
    circles = "\n".join(
        (
            f"<circle cx=\"{scaled_points[point][0]:.2f}\" "
            f"cy=\"{scaled_points[point][1]:.2f}\" r=\"2.3\" fill=\"#1f2937\" />"
        )
        for point in points
    )

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8" />
  <title>Visualizacao TSP</title>
  <style>
    body {{
      background: #0f172a;
      color: #e2e8f0;
      font-family: Arial, sans-serif;
      margin: 0;
      padding: 24px;
    }}
    .card {{
      max-width: 1260px;
      margin: 0 auto;
      background: #111827;
      border-radius: 16px;
      padding: 20px;
      box-shadow: 0 12px 40px rgba(0, 0, 0, 0.25);
    }}
    .legend {{
      display: flex;
      gap: 18px;
      margin-bottom: 14px;
      flex-wrap: wrap;
    }}
    .legend span {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }}
    .swatch {{
      width: 18px;
      height: 4px;
      border-radius: 999px;
      display: inline-block;
    }}
    svg {{
      width: 100%;
      height: auto;
      background: #f8fafc;
      border-radius: 12px;
    }}
    .caption {{
      margin-top: 12px;
      color: #cbd5e1;
      font-size: 14px;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Comparacao de heuristicas do TSP</h1>
    <div class="legend">
      <span><i class="swatch" style="background:#2563eb;"></i> nearest insertion: {nearest_tour.length():.4f}</span>
      <span><i class="swatch" style="background:#dc2626;"></i> smallest insertion: {smallest_tour.length():.4f}</span>
      <span><i class="swatch" style="background:#1f2937;"></i> cidades: {len(points)}</span>
    </div>
    <svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
      <polyline points="{escape(smallest_polyline)}" fill="none" stroke="#dc2626" stroke-width="1.4" opacity="0.75" />
      <polyline points="{escape(nearest_polyline)}" fill="none" stroke="#2563eb" stroke-width="1.4" opacity="0.75" />
      {circles}
    </svg>
    <p class="caption">Azul: nearest insertion. Vermelho: smallest insertion.</p>
  </div>
</body>
</html>
"""

    output_path.write_text(html, encoding="utf-8")

    if auto_open:
        webbrowser.open(output_path.resolve().as_uri())

    return output_path
