"""
Optional Module: Scikit-learn Machine Learning Fundamentals
Demonstrating data splitting, feature scaling, model training, and evaluation.
"""
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def demonstrate_sklearn_pipeline() -> dict:
    # 1. Synthetic classification dataset (100% synthetic, no external download needed)
    X, y = make_classification(
        n_samples=200,
        n_features=4,
        n_informative=3,
        n_redundant=1,
        random_state=42
    )
    
    # 2. Train / Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    
    # 3. Feature Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 4. Model Training (Logistic Regression)
    clf = LogisticRegression(random_state=42)
    clf.fit(X_train_scaled, y_train)
    
    # 5. Prediction & Evaluation
    y_pred = clf.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    return {
        "samples_trained": len(X_train),
        "samples_tested": len(X_test),
        "accuracy": round(float(acc), 4),
        "precision": round(float(prec), 4),
        "recall": round(float(rec), 4),
        "f1_score": round(float(f1), 4)
    }

if __name__ == "__main__":
    res = demonstrate_sklearn_pipeline()
    print("Scikit-learn Pipeline Verified:", res)
