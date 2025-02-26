from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List

from .ledger import Ledger

STATE = Path(".bill-split.json")


def load() -> Ledger:
    if not STATE.exists():
        return Ledger()
    data = json.loads(STATE.read_text())
    led = Ledger()
    for name in data.get("people", []):
        led.add_person(name)
    for it in data.get("items", []):
        led.add_item(it["label"], it["amount"], it["paid_by"], it["shares"])
    return led


def save(ledger: Ledger) -> None:
    data = {
        "people": [p.name for p in ledger.people],
        "items": [
            {
                "label": it.label,
                "amount": it.amount,
                "paid_by": it.paid_by,
                "shares": list(it.shares),
            }
            for it in ledger.items
        ],
    }
    STATE.write_text(json.dumps(data, indent=2))


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="bill-split", description="Split bills among friends")
    sp = ap.add_subparsers(dest="cmd", required=True)

    p_addp = sp.add_parser("add-person", help="Add a participant")
    p_addp.add_argument("name")

    p_addi = sp.add_parser("add-item", help="Add an item/expense")
    p_addi.add_argument("label")
    p_addi.add_argument("amount", type=float)
    p_addi.add_argument("--paid-by", required=True)
    p_addi.add_argument("--split", required=True, help="comma-separated shares matching people order")

    sp.add_parser("list", help="List people and items")
    sp.add_parser("summary", help="Show per-person net balance")

    ns = ap.parse_args(argv)
    ledger = load()

    if ns.cmd == "add-person":
        ledger.add_person(ns.name)
        save(ledger)
        print(f"added person: {ns.name}")
        return 0

    if ns.cmd == "add-item":
        shares = [int(x) for x in ns.split.split(",") if x.strip()]
        ledger.add_item(ns.label, ns.amount, ns.paid_by, shares)
        save(ledger)
        print(f"added item: {ns.label} {ns.amount} paid_by={ns.paid_by} shares={shares}")
        return 0

    if ns.cmd == "list":
        print("People:")
        for p in ledger.people:
            print(f" - {p.name}")
        print("Items:")
        for it in ledger.items:
            print(f" - {it.label}: {it.amount} by {it.paid_by} shares={list(it.shares)}")
        return 0

    if ns.cmd == "summary":
        bal = ledger.summary()
        for name, amt in bal.items():
            print(f"{name}: {amt:+.2f}")
        return 0

    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

