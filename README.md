# E-Commerce Price & Discount Tracker

A Python command-line project that records product prices over time, calculates historical price statistics, identifies possible buying opportunities, and exports CSV/text reports.

## Features

- Record multiple price observations for each product.
- Store records in `data/prices.json`.
- View current price, historical average, lowest and highest recorded prices.
- Calculate percentage change from the previous observation.
- Calculate how far the current price is below its historical average.
- Generate a simple buy signal when the current price is at least 10% below its recorded average.
- View a product's price history.
- Export reports to CSV and TXT.

## Requirements

- Python 3.10 or newer
- No third-party packages required.

## Run the project

Open a terminal in this project folder:

```bash
python main.py
```

On Windows, you can also use:

```powershell
py main.py
```

## Menu

1. Add product price
2. View all product summaries
3. View price history
4. Export summary reports
5. Exit

## Project structure

```text
ecommerce_price_discount_tracker/
│
├── main.py
├── README.md
├── data/
│   └── prices.json
├── reports/
│   └── (generated reports appear here)
└── tracker/
    ├── __init__.py
    ├── storage.py
    ├── analytics.py
    ├── reports.py
    └── cli.py
```

## How the buy signal works

The project compares the latest recorded price with the average of all recorded prices for that product.

A buy signal is shown when:

`current_price <= historical_average * 0.90`

This means the current price is at least 10% below the average in the available records.

This is a learning-project heuristic, not proof that a retailer's advertised discount is genuine. The result depends on how many observations you have collected and how frequently you record prices.

## Example

For a product with recorded prices of Rs. 32,999, Rs. 34,999 and Rs. 29,999:

- Historical average: Rs. 32,665.67
- Current price: Rs. 29,999
- Current price is about 8.16% below its historical average.
- The 10% buy-signal threshold is not met.

## Data format

Each observation is a JSON object:

```json
{
    "product_id": "phone-001",
    "name": "Nova X Smartphone",
    "category": "Electronics",
    "price": 29999,
    "date": "2026-12-01"
}
```

Use the same `product_id` each time you record a new price for the same product.
