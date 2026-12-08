"""План пополнения склада."""
import argparse
import json
from pathlib import Path



def analyze(data):
    orders = []
    for item in data:
        stock, trigger, target = (item[key] for key in ("on_hand", "reorder_at", "target"))
        if not 0 <= trigger <= target or stock < 0:
            raise ValueError("Проверьте границы запаса")
        if stock <= trigger and stock < target:
            orders.append(dict(sku=item["sku"], quantity=target-stock))
    return orders


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Путь к файлу JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = analyze(data)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f"Ошибка входных данных: {exc}\n")
    if isinstance(result, str):
        print(result, end="" if result.endswith("\n") else "\n")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
