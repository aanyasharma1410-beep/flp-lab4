import pandas as pd


def format_num(val):
    return int(val) if float(val).is_integer() else round(float(val), 2)


def main():
    n = int(input().strip())
    records = []
    for _ in range(n):
        parts = input().strip().replace(",", " ").split()
        name = parts[0]
        marks = float(parts[1])
        attendance = float(parts[2])
        records.append({"name": name, "marks": marks, "attendance": attendance})

    df = pd.DataFrame(records)

    if df.empty:
        print("No Eligible Students")
        return

    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        return

    eligible = eligible.sort_values(
        by=["marks", "name"], ascending=[False, True], kind="mergesort"
    )

    print("Eligible Students:")
    for _, row in eligible.iterrows():
        print(
            f"{row['name']} {format_num(row['marks'])} {format_num(row['attendance'])}"
        )


if __name__ == "__main__":
    main()
