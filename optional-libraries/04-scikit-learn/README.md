# Scikit-learn Machine Learning Fundamentals

Scikit-learn is the premier Python library for predictive data analysis and classical machine learning, built upon NumPy, SciPy, and Matplotlib.

## 🚀 Key Topics Covered
- Dataset synthesis (`make_classification`) and train/test partitioning.
- Data normalization (`StandardScaler`, `MinMaxScaler`).
- Supervised classification pipelines (`LogisticRegression`, `DecisionTreeClassifier`).
- Quantitative evaluation metrics (`accuracy_score`, `precision_score`, `recall_score`, `f1_score`).

## 💻 Runnable Example
Run [`examples.py`](./examples.py):
```bash
python examples.py
```

## 📝 Practice Exercise & Solution
**Exercise:** Build a train-test pipeline that standardizes features and trains a Decision Tree classifier, returning the test accuracy.

**Solution:**
```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def train_decision_tree(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = DecisionTreeClassifier(max_depth=4, random_state=42)
    model.fit(X_train, y_train)
    return accuracy_score(y_test, model.predict(X_test))
```

## 🔗 Official Documentation
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
