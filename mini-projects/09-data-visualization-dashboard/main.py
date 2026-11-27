"""
Mini-Project 09: Statistical Metrics Dashboard
Aggregates numerical distributions into formatted frequency distributions.
"""

class MetricsDashboard:
    @staticmethod
    def generate_ascii_distribution(values: list[int], bin_size: int = 10) -> list[str]:
        if not values:
            return ["No data available."]
        
        bins: dict[str, int] = {}
        for v in values:
            b_start = (v // bin_size) * bin_size
            b_end = b_start + bin_size - 1
            key = f"{b_start:02d}-{b_end:02d}"
            bins[key] = bins.get(key, 0) + 1
        
        chart = []
        for k in sorted(bins.keys()):
            bar = "█" * bins[k]
            chart.append(f"{k} | {bar} ({bins[k]})")
        return chart

if __name__ == "__main__":
    test_grades = [72, 75, 78, 82, 85, 88, 89, 91, 94, 98, 65, 68]
    dashboard = MetricsDashboard.generate_ascii_distribution(test_grades, bin_size=10)
    print("Score Distribution Chart:")
    for line in dashboard:
        print(" ", line)
