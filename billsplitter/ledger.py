from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from .models import Item, Person


@dataclass
class Ledger:
    people: List[Person] = field(default_factory=list)
    items: List[Item] = field(default_factory=list)

    def add_person(self, name: str) -> None:
        if any(p.name == name for p in self.people):
            return
        self.people.append(Person(name=name))

    def add_item(self, label: str, amount: float, paid_by: str, shares: List[int]) -> None:
        if not self.people:
            raise ValueError("add at least one person first")
        if paid_by not in {p.name for p in self.people}:
            raise ValueError("payer must be an existing person")
        if len(shares) != len(self.people):
            raise ValueError("shares must match number of people")
        if any(s < 0 for s in shares) or sum(shares) == 0:
            raise ValueError("invalid shares")
        self.items.append(Item(label=label, amount=float(amount), paid_by=paid_by, shares=tuple(shares)))

    def summary(self) -> Dict[str, float]:
        # positive means should receive; negative means owes
        balance: Dict[str, float] = {p.name: 0.0 for p in self.people}
        for it in self.items:
            total_shares = sum(it.shares)
            if total_shares <= 0:
                continue
            per_share = it.amount / total_shares
            # everyone owes their share
            for person, share in zip(self.people, it.shares):
                balance[person.name] -= per_share * share
            # payer paid upfront
            balance[it.paid_by] += it.amount
        # round to cents for display/use, avoid -0.00
        rounded = {k: round(v + 0.0000001, 2) for k, v in balance.items()}
        return {k: (0.0 if abs(val) < 0.005 else val) for k, val in rounded.items()}
