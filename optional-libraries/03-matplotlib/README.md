# Matplotlib Data Visualization

Matplotlib is a comprehensive library for creating static, animated, and interactive visualizations in Python.

## 🚀 Key Topics Covered
- Figure and Axes architecture (`plt.subplots()`).
- Chart types: Line plots, bar charts, scatter plots, and histograms.
- Headless / non-interactive rendering for scripts and automated reports (`matplotlib.use('Agg')`).
- Customizing titles, legends, labels, ticks, and color palettes.

## 💻 Runnable Example
Run [`examples.py`](./examples.py):
```bash
python examples.py
```

## 📝 Practice Exercise & Solution
**Exercise:** Create a headless function that generates a line plot comparing actual vs. predicted values and saves it to a PNG file.

**Solution:**
```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def plot_actual_vs_pred(actual, pred, filename="comparison.png"):
    fig, ax = plt.subplots()
    ax.plot(actual, label="Actual", marker="o")
    ax.plot(pred, label="Predicted", linestyle="--", marker="x")
    ax.legend()
    fig.savefig(filename)
    plt.close(fig)
```

## 🔗 Official Documentation
- [Matplotlib Tutorials](https://matplotlib.org/stable/tutorials/index.html)
