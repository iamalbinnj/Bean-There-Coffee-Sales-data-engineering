def remove_duplicates(dataframe):
    original_count = len(dataframe)

    dataframe = dataframe.drop_duplicates()

    removed_count = original_count - len(dataframe)

    print(f"Original records: {original_count}")
    print(f"Removed duplicates: {removed_count}")
    print(f"Remaining records: {len(dataframe)}")

    return dataframe


def standardize_store_names(dataframe):
    dataframe = dataframe.copy()

    dataframe["store"] = (
        dataframe["store"]
        .str.strip()
        .str.lower()
        .replace({
            "campus": "Campus",
            "airport": "Airport",
            "downtown": "Downtown",
            "down town": "Down Town",
            "campus store": "Campus Store",
            "airport t2": "Airport T2"
        })
    )

    return dataframe


def correct_negative_quantities(dataframe, confirmed_ids):
    dataframe = dataframe.copy()

    mask = (
        dataframe["transaction_id"].isin(confirmed_ids)
        & (dataframe["quantity"] < 0)
    )

    corrected_count = mask.sum()

    dataframe.loc[mask, "quantity"] = (
        dataframe.loc[mask, "quantity"].abs()
    )

    print(f"Negative quantities corrected: {corrected_count}")

    return dataframe


def handle_missing_values(dataframe):
    dataframe = dataframe.copy()

    # Preserve missing size and discount_code values
    print("Missing values retained for investigation:")
    print(dataframe[["size", "discount_code"]].isna().sum())

    return dataframe