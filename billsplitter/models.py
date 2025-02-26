from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Person:
    name: str


@dataclass(frozen=True)
class Item:
    label: str
    amount: float
    paid_by: str
    # split shares like [1,1,2] matching people order
    shares: tuple[int, ...]

