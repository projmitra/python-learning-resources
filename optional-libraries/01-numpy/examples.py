"""
Optional Module: NumPy Fundamentals
Demonstrating ndarray creation, vectorization, slicing, and linear algebra operations.
"""
import numpy as np

def demonstrate_numpy_operations():
    # 1. Array Creation & Reshaping
    arr_1d = np.array([10, 20, 30, 40, 50, 60], dtype=np.float64)
    arr_2d = arr_1d.reshape((2, 3))
    
    # 2. Vectorized Math (No Python Loops)
    squared = arr_2d ** 2
    normalized = (arr_2d - np.mean(arr_2d)) / np.std(arr_2d)
    
    # 3. Matrix Multiplication
    weights = np.array([[0.5], [1.0], [1.5]]) # shape (3, 1)
    projected = np.dot(arr_2d, weights) # shape (2, 1)
    
    return {
        "shape_2d": list(arr_2d.shape),
        "mean": float(np.round(np.mean(arr_2d), 2)),
        "std": float(np.round(np.std(arr_2d), 2)),
        "dot_product_shape": list(projected.shape)
    }

if __name__ == "__main__":
    res = demonstrate_numpy_operations()
    print("NumPy Operations Verified:", res)
