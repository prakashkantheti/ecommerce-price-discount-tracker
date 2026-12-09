from datetime import date
from pathlib import Path
from .storage import load_records, add_record
from .analytics import analyze_all, analyze_product, product_history
from .reports import export_csv, export_text_report


REPORT_DIR = Path(__file__).resolve().parent.parent / "reports"


def print_summary(item: dict) -> None:
    print(f"\\n{item['name']} ({item['product_id']})")
    print(f"Current price: Rs. {item['current_price']:.2f}")
    print(f"Historical average: Rs. {item['average_price']:.2f}")
    print(f"Lowest recorded: Rs. {item['lowest_price']:.2f}")
    print(f"Highest recorded: Rs. {item['highest_price']:.2f}")
    print(f"Below average: {item['below_average_percent']:.2f}%")
    if item["drop_percent"] is not None:
        print(f"Change from previous record: {item['drop_percent']:.2f}%")
    print("BUY SIGNAL" if item["buy_signal"] else "No buy signal")


def add_price() -> None:
    print("\\nAdd a price observation")
    product_id = input("Product ID (example: phone-001): ").strip()
    name = input("Product name: ").strip()
    category = input("Category: ").strip() or "Uncategorized"
    try:
        price = float(input("Price (Rs.): "))
        if price <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid price greater than zero.")
        return

    record_date = input(f"Date YYYY-MM-DD [default {date.today()}]: ").strip()
    if not record_date:
        record_date = date.today().isoformat()
    try:
        date.fromisoformat(record_date)
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    if not product_id or not name:
        print("Product ID and name are required.")
        return

    add_record({
        "product_id": product_id,
        "name": name,
        "category": category,
        "price": round(price, 2),
        "date": record_date,
    })
    print("Price observation saved.")


def show_all() -> None:
    records = load_records()
    summaries = analyze_all(records)
    if not summaries:
        print("No products found. Add a price or load sample data.")
        return
    for item in summaries:
        print_summary(item)


def show_history() -> None:
    product_id = input("Enter product ID: ").strip()
    history = product_history(load_records(), product_id)
    if not history:
        print("No history found for that product ID.")
        return
    print(f"\\nPrice history for {history[-1]['name']}")
    for row in history:
        print(f"{row['date']}  Rs. {float(row['price']):.2f}")


def export_reports() -> None:
    records = load_records()
    if not records:
        print("No records to export.")
        return
    csv_path = export_csv(records, REPORT_DIR / "price_summary.csv")
    txt_path = export_text_report(records, REPORT_DIR / "price_summary.txt")
    print(f"CSV report saved: {csv_path}")
    print(f"Text report saved: {txt_path}")


def main() -> None:
    while True:
        print("\\n=== E-Commerce Price & Discount Tracker ===")
        print("1. Add product price")
        print("2. View all product summaries")
        print("3. View price history")
        print("4. Export summary reports")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_price()
        elif choice == "2":
            show_all()
        elif choice == "3":
            show_history()
        elif choice == "4":
            export_reports()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select 1-5.")
