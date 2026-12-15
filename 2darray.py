import numpy as np
arr = np.array([[10, 20, 30],
                [40, 50, 60]])
print("Original 2D Array:")
print(arr)
print("First Row:", arr[0])
print("Second Row:", arr[1])
print("Element at (1,2):", arr[1, 2])
print("First Column:", arr[:, 0])
print("Array Shape:", arr.shape)
print("Array Size:", arr.size)
