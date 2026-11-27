"""
Mini-Project 10: Supervised Nearest-Centroid Classifier
Pure-Python demonstration of supervised classification.
"""
import math

class NearestCentroidClassifier:
    def __init__(self):
        self.centroids: dict[int, list[float]] = {}

    def fit(self, X: list[list[float]], y: list[int]) -> None:
        assert len(X) == len(y), "Features and labels must match."
        class_samples: dict[int, list[list[float]]] = {}
        for features, label in zip(X, y):
            class_samples.setdefault(label, []).append(features)
        
        self.centroids = {}
        for label, samples in class_samples.items():
            dim = len(samples[0])
            centroid = [sum(s[d] for s in samples) / len(samples) for d in range(dim)]
            self.centroids[label] = centroid

    def predict_one(self, x: list[float]) -> int:
        best_label = -1
        min_dist = float("inf")
        for label, centroid in self.centroids.items():
            dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(x, centroid)))
            if dist < min_dist:
                min_dist = dist
                best_label = label
        return best_label

    def predict(self, X: list[list[float]]) -> list[int]:
        return [self.predict_one(x) for x in X]

if __name__ == "__main__":
    # Two synthetic clusters in 2D space: Class 0 around (2, 2), Class 1 around (8, 8)
    train_X = [[1.8, 2.1], [2.2, 1.9], [2.0, 2.3], [7.9, 8.2], [8.1, 7.8], [8.3, 8.1]]
    train_y = [0, 0, 0, 1, 1, 1]

    clf = NearestCentroidClassifier()
    clf.fit(train_X, train_y)

    test_samples = [[2.1, 2.0], [8.0, 7.9]]
    predictions = clf.predict(test_samples)
    print("Test Samples Predictions:", predictions, "(Expected: [0, 1])")
