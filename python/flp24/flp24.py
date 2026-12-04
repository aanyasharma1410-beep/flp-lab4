import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        parts = input().strip().replace(",", " ").split()
        product = parts[0]
        category = parts[1]
        quantity = int(float(parts[2]))
        price = float(parts[3])
        revenue = quantity * price
        records.append(
            {
                "product": product,
                "category": category,
                "quantity": quantity,
                "price": price,
                "revenue": revenue,
            }
        )

    df = pd.DataFrame(records)

    # 1. Total Revenue
    total_revenue = df["revenue"].sum()

    # 2. Aggregate revenue by product to find Top Product(s)
    product_rev = df.groupby("product")["revenue"].sum()
    max_prod_rev = product_rev.max()
    top_products = sorted(
        product_rev[product_rev.round(6) == round(max_prod_rev, 6)].index.tolist()
    )

    # 3. Aggregate revenue by category (sorted highest revenue first)
    cat_df = (
        df.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values(by=["revenue", "category"], ascending=[False, True])
    )
    cat_df["revenue"] = cat_df["revenue"].round(2)

    # 4. Save category_report.csv
    cat_df.to_csv("category_report.csv", index=False)

    # 5. Save Seaborn bar chart category_sales.png
    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=cat_df,
        x="category",
        y="revenue",
        hue="category",
        palette="viridis",
        legend=False,
    )
    plt.title("Category-wise Revenue")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("category_sales.png")
    plt.close()

    # 6. Print Report Summary
    print(f"Total Revenue: {total_revenue:.2f}")
    print(f"Top Product: {', '.join(top_products)}")
    print("Category Revenue:")
    for _, row in cat_df.iterrows():
        print(f"{row['category']}: {row['revenue']:.2f}")


if __name__ == "__main__":
    main()
