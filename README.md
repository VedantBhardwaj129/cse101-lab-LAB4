# CSE101-2 Lab 4 — FPL19: NumPy Array Analyzer
Student: Vedant Bhardwaj, ID 2601730117, Section E (AI/ML), B.Tech CSE, K.R. Mangalam University.
## Program
`numpy_array_analyzer.py` — reads n and n integers, creates a NumPy array, displays maximum, minimum and mean (2 dp), elements at indices 1, 3, 5, ... using slicing `arr[1::2]`, and adds 5 to every element with a vectorized operation.
## How to Run
```bash
pip install numpy
python3 numpy_array_analyzer.py
```
## Sample 1
Input:
```
5
10 20 30 40 50
```
Output:
```
Maximum: 50
Minimum: 10
Mean: 30.00
Odd Index Elements: [20, 40]
Array after adding 5: [15, 25, 35, 45, 55]
```
## Sample 2 (negative numbers and zero)
Input:
```
6
-5 0 3 -2 8 7
```
Output:
```
Maximum: 8
Minimum: -5
Mean: 1.83
Odd Index Elements: [0, -2, 7]
Array after adding 5: [0, 5, 8, 3, 13, 12]
```
## Sample 3
Input:
```
2
100 -100
```
Output:
```
Maximum: 100
Minimum: -100
Mean: 0.00
Odd Index Elements: [-100]
Array after adding 5: [105, -95]
```
