
def validate_dataframe(dataframe):
    errors = []

    required_columns = [
        "transaction_id",
        "timestamp",
        "store",
        "product",
        "category",
        "size",
        "unit_price",
        "quantity",
        "payment_method",
        "discount_code",
    ]

    missing_columns = set(required_columns) - set(dataframe.columns)

    if missing_columns:
        errors.append(f"Missing columns: {sorted(missing_columns)}")
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return False

    if dataframe.duplicated().sum() > 0:
        errors.append("Duplicate rows found")

    if (dataframe["quantity"] < 0).sum() > 0:
        errors.append("Negative quantities found")

    if (dataframe["unit_price"] < 0).sum() > 0:
        errors.append("Negative unit prices found")

    if dataframe["transaction_id"].isna().sum() > 0:
        errors.append("Missing transaction IDs")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return False

    print("VALIDATION PASSED")
    print(f"Records: {len(dataframe)}")
    print(f"Columns: {len(dataframe.columns)}")
    print(f"Duplicate rows: {dataframe.duplicated().sum()}")
    print(f"Negative quantities: {(dataframe['quantity'] < 0).sum()}")
    print(f"Negative prices: {(dataframe['unit_price'] < 0).sum()}")

    return True
