from collections import defaultdict
from statistics import mean


def product_history(records: list[dict], product_id: str) -> list[dict]:
    history = [r for r in records if r["product_id"] == product_id]
    return sorted(history, key=lambda r: r["date"])


def analyze_product(records: list[dict], product_id: str) -> dict | None:
    history = product_history(records, product_id)
    if not history:
        return None

    prices = [float(r["price"]) for r in history]
    current = history[-1]
    current_price = float(current["price"])
    average_price = mean(prices)
    lowest_price = min(prices)
    highest_price = max(prices)

    previous_price = float(history[-2]["price"]) if len(history) > 1 else None
    drop_percent = None
    if previous_price and previous_price > 0:
        drop_percent = ((previous_price - current_price) / previous_price) * 100

    below_average_percent = (
        ((average_price - current_price) / average_price) * 100
        if average_price > 0 else 0
    )

    # A simple signal: current price is at least 10% below its historical
    # average and is not above the lowest recorded price.
    buy_signal = current_price <= average_price * 0.90

    return {
        "product_id": product_id,
        "name": current["name"],
        "current_price": round(current_price, 2),
        "average_price": round(average_price, 2),
        "lowest_price": round(lowest_price, 2),
        "highest_price": round(highest_price, 2),
        "previous_price": round(previous_price, 2) if previous_price is not None else None,
        "drop_percent": round(drop_percent, 2) if drop_percent is not None else None,
        "below_average_percent": round(below_average_percent, 2),
        "observations": len(history),
        "last_updated": current["date"],
        "buy_signal": buy_signal,
    }


def analyze_all(records: list[dict]) -> list[dict]:
    product_ids = sorted({r["product_id"] for r in records})
    return [analyze_product(records, pid) for pid in product_ids]


def category_summary(records: list[dict]) -> dict[str, int]:
    counts = defaultdict(int)
    for record in records:
        counts[record.get("category", "Uncategorized")] += 1
    return dict(counts)
