# NumPy Fundamentals

NumPy (Numerical Python) is the foundational package for scientific computing in Python, providing multidimensional array objects (`ndarray`) and optimized linear algebra routines implemented in C.

## 🚀 Key Topics Covered
- Multidimensional arrays vs. Python lists (memory contiguous layouts).
- Vectorization and broadcasting (eliminating slow Python `for` loops).
- Slicing, boolean masking, and indexing.
- Matrix multiplication (`np.dot`, `@` operator) and statistical reductions.

## 💻 Runnable Example
Run [`examples.py`](./examples.py):
```bash
python examples.py
```

## 📝 Practice Exercise & Solution
**Exercise:** Write a function `standardize_matrix(matrix: np.ndarray) -> np.ndarray` that subtracts the mean of each column and divides by its standard deviation.

**Solution:**
```python
def standardize_matrix(matrix: np.ndarray) -> np.ndarray:
    mean = np.mean(matrix, axis=0)
    std = np.std(matrix, axis=0)
    # Avoid zero division
    std_safe = np.where(std == 0, 1.0, std)
    return (matrix - mean) / std_safe
```

## 🔗 Official Documentation
- [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html)
