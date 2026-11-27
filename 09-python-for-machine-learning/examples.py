"""
Module 09: Applied Machine Learning Fundamentals
Demonstrating feature normalization, train-test splitting, and evaluation metrics.
"""

def min_max_normalize(features: list[float]) -> list[float]:
    min_v, max_v = min(features), max(features)
    if min_v == max_v:
        return [0.0 for _ in features]
    return [round((x - min_v) / (max_v - min_v), 4) for x in features]

def train_test_split_dataset(data: list, test_ratio: float = 0.2):
    split_index = int(len(data) * (1.0 - test_ratio))
    return data[:split_index], data[split_index:]

def compute_classification_metrics(y_true: list[int], y_pred: list[int]) -> dict:
    assert len(y_true) == len(y_pred), "Label lengths must match."
    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)
    
    total = len(y_true)
    accuracy = (tp + tn) / total if total > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    return {
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4)
    }

if __name__ == "__main__":
    true_labels = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]
    pred_labels = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
    metrics = compute_classification_metrics(true_labels, pred_labels)
    print("Classification Evaluation Metrics:", metrics)
