import csv
from pathlib import Path
from .analytics import analyze_all


def export_csv(records: list[dict], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    summaries = analyze_all(records)
    columns = [
        "product_id", "name", "current_price", "average_price",
        "lowest_price", "highest_price", "previous_price",
        "drop_percent", "below_average_percent", "observations",
        "last_updated", "buy_signal"
    ]
    with output_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        for row in summaries:
            writer.writerow(row)
    return output_path


def export_text_report(records: list[dict], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    summaries = analyze_all(records)
    lines = [
        "E-COMMERCE PRICE & DISCOUNT TRACKER",
        "=" * 42,
        f"Products tracked: {len(summaries)}",
        f"Price observations: {len(records)}",
        "",
    ]
    for item in summaries:
        signal = "BUY SIGNAL" if item["buy_signal"] else "No buy signal"
        lines.extend([
            f"{item['name']} ({item['product_id']})",
            f"  Current price:       Rs. {item['current_price']:.2f}",
            f"  Historical average:  Rs. {item['average_price']:.2f}",
            f"  Lowest recorded:     Rs. {item['lowest_price']:.2f}",
            f"  Highest recorded:    Rs. {item['highest_price']:.2f}",
            f"  Below average:       {item['below_average_percent']:.2f}%",
            f"  Signal:              {signal}",
            "",
        ])
    output_path.write_text("\\n".join(lines), encoding="utf-8")
    return output_path
