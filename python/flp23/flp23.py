import pandas as pd


def format_num(val):
    return int(val) if float(val).is_integer() else round(float(val), 2)


def main():
    first_line = input().strip().split()
    n = int(first_line[0])

    rows = []
    for _ in range(n):
        parts = input().strip().replace(",", " ").split()
        name = parts[0]
        marks = [float(x) for x in parts[1:-1]]
        attendance = float(parts[-1])

        avg = sum(marks) / len(marks)
        passed = all(m >= 40 for m in marks) and (attendance >= 75)
        status = "Pass" if passed else "Fail"

        row = {"name": name}
        for idx, m in enumerate(marks, start=1):
            row[f"subject{idx}"] = format_num(m)
        row["attendance"] = format_num(attendance)
        row["average"] = round(avg, 2)
        row["status"] = status
        row["_raw_avg"] = avg
        rows.append(row)

    df = pd.DataFrame(rows)

    # Save student_report.csv without the internal helper column
    report_df = df.drop(columns=["_raw_avg"])
    report_df.to_csv("student_report.csv", index=False)

    print("Student Averages:")
    for _, r in df.iterrows():
        print(f"{r['name']}: {r['_raw_avg']:.2f} ({r['status']})")

    class_avg = df["_raw_avg"].mean()
    max_avg = df["_raw_avg"].max()
    toppers = df[df["_raw_avg"].round(6) == round(max_avg, 6)]["name"].tolist()

    pass_count = int((df["status"] == "Pass").sum())
    failing_names = df[df["status"] == "Fail"]["name"].tolist()
    failing_str = ", ".join(failing_names) if failing_names else "None"

    print(f"Class Average: {class_avg:.2f}")
    print(f"Topper: {', '.join(toppers)}")
    print(f"Pass Count: {pass_count}")
    print(f"Failing Students: {failing_str}")


if __name__ == "__main__":
    main()
