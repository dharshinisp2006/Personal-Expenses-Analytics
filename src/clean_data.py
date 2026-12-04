"""Clean datasets/raw/expenses.csv and write a processed copy.

The raw CSV is only read. Any row that fails a check is printed and then
removed, so problems stay visible instead of being filled in quietly.
"""

from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = PROJECT_ROOT / "datasets" / "raw" / "expenses.csv"
CLEAN_PATH = PROJECT_ROOT / "datasets" / "processed" / "cleaned_expenses.csv"

REQUIRED_COLUMNS = [
    "Transaction_ID",
    "Date",
    "Category",
    "Amount",
    "Payment_Method",
    "Description",
]

# These are the only values the rest of the project should treat as valid.
# They match the categories and payment methods used to generate the raw file.
ALLOWED_CATEGORIES = {
    "Food",
    "Shopping",
    "Transport",
    "Education",
    "Entertainment",
    "Healthcare",
    "Bills",
    "Groceries",
    "Travel",
}
ALLOWED_PAYMENT_METHODS = {"UPI", "Cash", "Debit Card", "Credit Card"}

TEXT_COLUMNS = ["Transaction_ID", "Category", "Payment_Method", "Description"]


def drop_invalid(frame: pd.DataFrame, invalid: pd.Series, reason: str) -> tuple[pd.DataFrame, int]:
    """Print rows that fail one check, then return the frame without those rows."""
    invalid = invalid.fillna(False)
    count = int(invalid.sum())
    if count == 0:
        print(f"\n{reason}: none found.")
        return frame, 0

    print(f"\n{reason}: {count} row(s) will be removed.")
    preview = frame.loc[invalid]
    if count > 15:
        print(preview.head(15).to_string(index=False))
        print(f"... {count - 15} more row(s) not shown. The count above includes them.")
    else:
        print(preview.to_string(index=False))
    return frame.loc[~invalid].copy(), count


def main() -> None:
    if not RAW_PATH.is_file():
        raise SystemExit(f"Raw dataset not found: {RAW_PATH}")

    raw = pd.read_csv(RAW_PATH)
    rows_before = len(raw)

    print("Raw dataset profile")
    print(f"File: {RAW_PATH}")
    print(f"Shape: {raw.shape[0]} rows, {raw.shape[1]} columns")
    print("\nColumn names:")
    print(", ".join(raw.columns))
    print("\nData types:")
    print(raw.dtypes.to_string())

    missing_columns = [name for name in REQUIRED_COLUMNS if name not in raw.columns]
    if missing_columns:
        raise SystemExit(
            "Cleaning stopped. The raw file is missing required columns: "
            + ", ".join(missing_columns)
        )

    print("\nMissing values:")
    missing_counts = raw[REQUIRED_COLUMNS].isna().sum()
    missing_report = pd.DataFrame(
        {
            "Missing_count": missing_counts,
            "Missing_percent": (missing_counts / rows_before * 100).round(2),
        }
    )
    print(missing_report.to_string())

    exact_duplicate_count = int(raw.duplicated().sum())
    id_duplicate_count = int(raw.duplicated(subset=["Transaction_ID"]).sum())
    print(f"\nExact duplicate rows: {exact_duplicate_count}")
    print(f"Rows whose Transaction_ID is repeated: {id_duplicate_count}")

    cleaned = raw[REQUIRED_COLUMNS].copy()

    # Extra spaces would make "Food" and "Food " look like different categories.
    for column in TEXT_COLUMNS:
        cleaned[column] = cleaned[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )
        blank_text = cleaned[column].apply(lambda value: isinstance(value, str) and value == "")
        cleaned.loc[blank_text, column] = pd.NA

    print("\nChecks that can remove rows")
    removed = {}

    missing_id = cleaned["Transaction_ID"].isna()
    cleaned, removed["missing Transaction_ID"] = drop_invalid(
        cleaned, missing_id, "Missing Transaction_ID"
    )

    cleaned["Date"] = pd.to_datetime(cleaned["Date"], format="%Y-%m-%d", errors="coerce")
    invalid_dates = cleaned["Date"].isna()
    cleaned, removed["invalid Date"] = drop_invalid(
        cleaned, invalid_dates, "Invalid or missing Date"
    )

    # Accept plain numbers and values that still contain a rupee sign or commas.
    amount_text = (
        cleaned["Amount"]
        .astype(str)
        .str.replace("₹", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    cleaned["Amount"] = pd.to_numeric(amount_text, errors="coerce")
    invalid_amounts = cleaned["Amount"].isna() | (cleaned["Amount"] <= 0)
    cleaned, removed["invalid Amount"] = drop_invalid(
        cleaned, invalid_amounts, "Missing, non-numeric, or non-positive Amount"
    )
    cleaned["Amount"] = cleaned["Amount"].round(2)

    invalid_categories = cleaned["Category"].isna() | ~cleaned["Category"].isin(ALLOWED_CATEGORIES)
    if invalid_categories.any():
        print("\nCategory values outside the allowed list:")
        print(cleaned.loc[invalid_categories, "Category"].value_counts(dropna=False).to_string())
    cleaned, removed["invalid Category"] = drop_invalid(
        cleaned, invalid_categories, "Missing or unknown Category"
    )

    invalid_payments = cleaned["Payment_Method"].isna() | ~cleaned["Payment_Method"].isin(
        ALLOWED_PAYMENT_METHODS
    )
    if invalid_payments.any():
        print("\nPayment_Method values outside the allowed list:")
        print(
            cleaned.loc[invalid_payments, "Payment_Method"]
            .value_counts(dropna=False)
            .to_string()
        )
    cleaned, removed["invalid Payment_Method"] = drop_invalid(
        cleaned, invalid_payments, "Missing or unknown Payment_Method"
    )

    blank_descriptions = int(cleaned["Description"].isna().sum())
    print(f"\nBlank Description values kept: {blank_descriptions}")
    print("A blank description is reported, and the row is kept, because the amount and category are still usable.")

    exact_duplicates = cleaned.duplicated(keep="first")
    cleaned, removed["exact duplicate rows"] = drop_invalid(
        cleaned, exact_duplicates, "Exact duplicate rows"
    )

    repeated_ids = cleaned.duplicated(subset=["Transaction_ID"], keep="first")
    cleaned, removed["repeated Transaction_ID"] = drop_invalid(
        cleaned, repeated_ids, "Repeated Transaction_ID (first copy kept)"
    )

    cleaned = cleaned.sort_values(["Date", "Transaction_ID"], kind="mergesort").reset_index(drop=True)

    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=False, date_format="%Y-%m-%d")

    rows_after = len(cleaned)
    rows_removed = rows_before - rows_after

    print("\nBefore-and-after summary")
    print(f"Rows before cleaning: {rows_before}")
    print(f"Rows removed: {rows_removed}")
    for reason, count in removed.items():
        print(f"  - {reason}: {count}")
    print(f"Rows after cleaning: {rows_after}")
    print(f"Saved cleaned dataset to {CLEAN_PATH}")
    print("The original file in datasets/raw/ was not modified.")
    print("\nCleaned data types:")
    print(cleaned.dtypes.to_string())


if __name__ == "__main__":
    main()
