import numpy as np


def format_num(val):
    return int(val) if float(val).is_integer() else round(float(val), 4)


def main():
    n = int(input().strip())
    nums = []
    while len(nums) < n:
        nums.extend(map(float, input().split()))

    arr = np.array(nums[:n])

    max_val = format_num(np.max(arr))
    min_val = format_num(np.min(arr))
    mean_val = np.mean(arr)
    odd_elements = [format_num(x) for x in arr[1::2]]
    plus_five = [format_num(x) for x in (arr + 5)]

    print(f"Max: {max_val}")
    print(f"Min: {min_val}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Elements at Odd Indices: {odd_elements}")
    print(f"Elements Plus 5: {plus_five}")


if __name__ == "__main__":
    main()
