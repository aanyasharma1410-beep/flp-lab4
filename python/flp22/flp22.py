import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def format_num(val):
    return int(val) if float(val).is_integer() else round(float(val), 2)


def main():
    n = int(input().strip())
    labels = []
    sales = []

    for _ in range(n):
        line = input().strip().replace(",", " ")
        label, val = line.rsplit(None, 1)
        labels.append(label.strip())
        sales.append(float(val))

    # 1. Save Matplotlib Line Chart (preserves input order)
    plt.figure(figsize=(8, 5))
    plt.plot(labels, sales, marker="o", linestyle="-", color="steelblue", linewidth=2)
    plt.title("Sales Trend (Line Chart)")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("sales_line.png")
    plt.close()

    # 2. Save Seaborn Bar Chart (preserves input order)
    df = pd.DataFrame({"Label": labels, "Sales": sales})
    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=df,
        x="Label",
        y="Sales",
        order=labels,
        hue="Label",
        palette="viridis",
        legend=False,
    )
    plt.title("Sales Comparison (Bar Chart)")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_bar.png")
    plt.close()

    # 3. Print Summary Statistics
    total_sales = sum(sales)
    highest_label = labels[sales.index(max(sales))]

    print(f"Total Sales: {format_num(total_sales)}")
    print(f"Highest Selling: {highest_label}")


if __name__ == "__main__":
    main()
