import pandas as pd


def main():
    n = int(input().strip())
    records = []
    for _ in range(n):
        parts = input().strip().replace(",", " ").split()
        category = parts[0]
        raw_val = parts[1].strip()
        value = None if raw_val.upper() in ("NA", "NAN", "NONE") else float(raw_val)
        records.append({"category": category, "value": value})

    df = pd.DataFrame(records)

    missing_filled = int(df["value"].isna().sum())

    category_means = df.groupby("category")["value"].transform("mean")
    df["value"] = df["value"].fillna(category_means).fillna(0.0)

    df.to_csv("cleaned_data.csv", index=False)

    final_averages = df.groupby("category")["value"].mean().sort_index()

    print(f"Missing Values Filled: {missing_filled}")
    print("Category Averages:")
    for category, avg in final_averages.items():
        print(f"{category}: {avg:.2f}")


if __name__ == "__main__":
    main()
