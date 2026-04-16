from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator, Optional

from point import Point


@dataclass
class _Node:
    point: Point
    next: Optional["_Node"] = None


class Tour:
    def __init__(self) -> None:
        self.head: Optional[_Node] = None
        self._size = 0

    def size(self) -> int:
        return self._size

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Point]:
        if self.head is None:
            return

        current = self.head
        for _ in range(self._size):
            yield current.point
            assert current.next is not None
            current = current.next

    def _iter_nodes(self) -> Iterator[_Node]:
        if self.head is None:
            return

        current = self.head
        for _ in range(self._size):
            yield current
            assert current.next is not None
            current = current.next

    def to_list(self) -> list[Point]:
        return list(self)

    def show(self) -> str:
        return "\n".join(str(point) for point in self)

    def length(self) -> float:
        if self.head is None or self._size == 1:
            return 0.0

        total = 0.0
        current = self.head
        for _ in range(self._size):
            assert current.next is not None
            total += current.point.distance_to(current.next.point)
            current = current.next
        return total

    def _insert_after(self, node: _Node, point: Point) -> None:
        new_node = _Node(point=point, next=node.next)
        node.next = new_node
        self._size += 1

    def _start_tour(self, point: Point) -> None:
        node = _Node(point=point)
        node.next = node
        self.head = node
        self._size = 1

    def insert_nearest(self, point: Point) -> None:
        if self.head is None:
            self._start_tour(point)
            return

        best_node = self.head
        best_distance = self.head.point.distance_to(point)

        for node in self._iter_nodes():
            candidate_distance = node.point.distance_to(point)
            if candidate_distance < best_distance:
                best_distance = candidate_distance
                best_node = node

        self._insert_after(best_node, point)

    def insertNearest(self, point: Point) -> None:
        self.insert_nearest(point)

    def insert_smallest(self, point: Point) -> None:
        if self.head is None:
            self._start_tour(point)
            return

        best_node = self.head
        assert self.head.next is not None
        best_increase = (
            self.head.point.distance_to(point)
            + point.distance_to(self.head.next.point)
            - self.head.point.distance_to(self.head.next.point)
        )

        for node in self._iter_nodes():
            assert node.next is not None
            current_increase = (
                node.point.distance_to(point)
                + point.distance_to(node.next.point)
                - node.point.distance_to(node.next.point)
            )
            if current_increase < best_increase:
                best_increase = current_increase
                best_node = node

        self._insert_after(best_node, point)

    def insertSmallest(self, point: Point) -> None:
        self.insert_smallest(point)
