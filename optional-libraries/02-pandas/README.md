# Pandas Data Manipulation

Pandas provides fast, flexible, and expressive data structures (`Series` and `DataFrame`) designed to make working with structured and tabular data intuitive.

## 🚀 Key Topics Covered
- `Series` (1D labeled array) and `DataFrame` (2D tabular structure).
- Boolean indexing, `.loc`, and `.iloc` accessors.
- Handling missing data (`dropna`, `fillna`).
- GroupBy operations (`df.groupby().agg()`) and pivot tables.

## 💻 Runnable Example
Run [`examples.py`](./examples.py):
```bash
python examples.py
```

## 📝 Practice Exercise & Solution
**Exercise:** Given a DataFrame with student scores, filter out scores below 40 and calculate the median score per department.

**Solution:**
```python
def passing_median_by_dept(df: pd.DataFrame) -> pd.Series:
    passing = df[df["score"] >= 40]
    return passing.groupby("department")["score"].median()
```

## 🔗 Official Documentation
- [Pandas Getting Started](https://pandas.pydata.org/docs/getting_started/index.html)
