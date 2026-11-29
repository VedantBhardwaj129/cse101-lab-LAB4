"""FPL19: NumPy Array Analyzer - CSE101-2 Lab 4
Reads n and n integers, creates a NumPy array and displays:
max, min, mean (2 dp), elements at odd indices, and array + 5.
"""
import numpy as np

def main():
    n = int(input())
    arr = np.array(list(map(int, input().split()))[:n])
    print(f"Maximum: {int(np.max(arr))}")
    print(f"Minimum: {int(np.min(arr))}")
    print(f"Mean: {np.mean(arr):.2f}")
    print(f"Odd Index Elements: {arr[1::2].tolist()}")
    print(f"Array after adding 5: {(arr + 5).tolist()}")

if __name__ == "__main__":
    main()
