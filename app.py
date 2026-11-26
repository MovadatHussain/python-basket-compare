"""Compare the cost of an entire shopping list at different shops."""
import argparse
import json
from pathlib import Path


def run(data):
    basket = data["basket"]
    totals = {}
    for shop, prices in data["shops"].items():
        if any(type(x) is not int or x < 0 for x in [*basket.values(), *prices.values()]):
            raise ValueError("expected nonnegative integers")
        if basket.keys() <= prices.keys():
            totals[shop] = sum(q * prices[item] for item, q in basket.items())
    return dict(sorted(totals.items(), key=lambda row: (row[1], row[0])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(run(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, AttributeError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
