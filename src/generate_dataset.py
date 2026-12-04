"""Create a synthetic personal expense dataset for January–December 2026.

Running this file writes datasets/raw/expenses.csv. The same random seed
always produces the same 500 rows.
"""

from pathlib import Path

import numpy as np
import pandas as pd

RANDOM_SEED = 42
RECORD_COUNT = 500

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = PROJECT_ROOT / "datasets" / "raw" / "expenses.csv"

# Each entry is (description, minimum rupees, maximum rupees).
# A description is chosen first, then an amount inside that range,
# so a mobile recharge stays small and a room-rent payment stays large.
EXPENSE_OPTIONS = {
    "Food": [
        ("Swiggy lunch order", 120, 450),
        ("Zomato dinner order", 180, 750),
        ("College canteen meal", 40, 150),
        ("Cafe coffee and snack", 80, 350),
        ("Street food snacks", 30, 160),
        ("Restaurant dinner with friends", 350, 1800),
        ("Breakfast at a local hotel", 50, 220),
        ("Domino's pizza order", 250, 950),
    ],
    "Groceries": [
        ("BigBasket weekly groceries", 600, 2500),
        ("DMart household items", 400, 3200),
        ("Local kirana store purchase", 80, 700),
        ("Milk, vegetables and fruits", 60, 450),
        ("Blinkit quick grocery order", 150, 900),
        ("Reliance Smart grocery run", 500, 2800),
    ],
    "Shopping": [
        ("Amazon order", 250, 4500),
        ("Myntra clothing purchase", 500, 4000),
        ("Flipkart accessory", 200, 3500),
        ("Footwear from a local store", 600, 3500),
        ("Personal care items", 120, 900),
        ("Mobile accessories", 150, 2500),
    ],
    "Transport": [
        ("Metro card recharge", 100, 500),
        ("Ola cab ride", 80, 450),
        ("Uber ride", 90, 500),
        ("Auto rickshaw fare", 30, 180),
        ("Petrol fill", 200, 1500),
        ("City bus ticket", 15, 60),
        ("Rapido bike ride", 25, 160),
    ],
    "Education": [
        ("Textbook from the college store", 250, 1400),
        ("Online course fee", 399, 2499),
        ("College exam fee", 500, 3000),
        ("Photocopy and printing", 10, 180),
        ("Notebooks and pens", 40, 350),
        ("Workshop registration fee", 200, 2000),
    ],
    "Entertainment": [
        ("PVR movie tickets", 200, 800),
        ("Netflix monthly subscription", 149, 649),
        ("Spotify Premium", 119, 179),
        ("College fest ticket", 150, 800),
        ("Mobile game recharge", 50, 500),
        ("Weekend outing", 200, 2000),
    ],
    "Healthcare": [
        ("Pharmacy medicines", 80, 900),
        ("Doctor consultation", 300, 1500),
        ("Diagnostic lab test", 400, 2500),
        ("Apollo Pharmacy purchase", 100, 1200),
        ("Dental checkup", 500, 3000),
    ],
    "Bills": [
        ("Electricity bill", 500, 2800),
        ("Mobile recharge", 199, 999),
        ("Broadband bill", 499, 1499),
        ("Cooking gas refill", 850, 1150),
        ("Water bill", 100, 500),
        ("Monthly room rent", 7000, 15000),
    ],
    "Travel": [
        ("IRCTC train ticket", 250, 2800),
        ("Intercity bus ticket", 400, 2000),
        ("Domestic flight ticket", 2800, 12000),
        ("Hotel stay", 1500, 6500),
        ("Cab to the railway station", 120, 600),
    ],
}

# Everyday spending (food, groceries, transport) appears more often
# than travel or healthcare.
CATEGORY_WEIGHTS = {
    "Food": 0.22,
    "Groceries": 0.16,
    "Transport": 0.15,
    "Shopping": 0.12,
    "Bills": 0.10,
    "Entertainment": 0.09,
    "Education": 0.07,
    "Healthcare": 0.05,
    "Travel": 0.04,
}

PAYMENT_METHODS = ["UPI", "Cash", "Debit Card", "Credit Card"]
PAYMENT_WEIGHTS = [0.55, 0.15, 0.18, 0.12]


def build_expenses(record_count: int, seed: int) -> pd.DataFrame:
    """Return a table of synthetic expenses. The seed keeps the result fixed."""
    rng = np.random.default_rng(seed)

    categories = list(CATEGORY_WEIGHTS.keys())
    category_probabilities = list(CATEGORY_WEIGHTS.values())
    chosen_categories = rng.choice(
        categories, size=record_count, p=category_probabilities
    )

    # 2026 is not a leap year, so day 0 is 1 Jan and day 364 is 31 Dec.
    start_date = np.datetime64("2026-01-01")
    day_offsets = rng.integers(0, 365, size=record_count)
    dates = start_date + day_offsets.astype("timedelta64[D]")

    descriptions = []
    amounts = []
    for category in chosen_categories:
        options = EXPENSE_OPTIONS[category]
        option_index = int(rng.integers(0, len(options)))
        description, low, high = options[option_index]
        amount = round(float(rng.uniform(low, high)), 2)
        descriptions.append(description)
        amounts.append(amount)

    payment_methods = rng.choice(
        PAYMENT_METHODS, size=record_count, p=PAYMENT_WEIGHTS
    )

    expenses = pd.DataFrame(
        {
            "Date": pd.to_datetime(dates),
            "Category": chosen_categories,
            "Amount": amounts,
            "Payment_Method": payment_methods,
            "Description": descriptions,
        }
    )

    # Chronological order, then give each row a stable ID.
    expenses = expenses.sort_values("Date", kind="mergesort").reset_index(drop=True)
    expenses.insert(
        0,
        "Transaction_ID",
        [f"TXN{number:04d}" for number in range(1, record_count + 1)],
    )
    expenses["Date"] = expenses["Date"].dt.strftime("%Y-%m-%d")
    return expenses


def main() -> None:
    expenses = build_expenses(RECORD_COUNT, RANDOM_SEED)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    expenses.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(expenses)} records to {OUTPUT_PATH}")
    print(f"Columns: {', '.join(expenses.columns)}")
    print(f"Date range: {expenses['Date'].min()} to {expenses['Date'].max()}")
    print(f"Amount range (INR): {expenses['Amount'].min():.2f} to {expenses['Amount'].max():.2f}")
    print("\nRecords per category:")
    print(expenses["Category"].value_counts().to_string())
    print("\nRecords per payment method:")
    print(expenses["Payment_Method"].value_counts().to_string())


if __name__ == "__main__":
    main()
