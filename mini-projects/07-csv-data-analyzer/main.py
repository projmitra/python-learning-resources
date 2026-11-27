"""
Mini-Project 07: CSV Data Analyzer
Reads tabular CSV data and computes descriptive statistics.
"""
import csv
import io

class TabularAnalyzer:
    @staticmethod
    def analyze_numeric_column(csv_data: str, column_name: str) -> dict:
        reader = csv.DictReader(io.StringIO(csv_data))
        values = []
        for row in reader:
            if column_name in row and row[column_name].strip():
                try:
                    values.append(float(row[column_name].strip()))
                except ValueError:
                    continue
        
        if not values:
            return {"count": 0, "mean": 0.0, "min": 0.0, "max": 0.0}
        
        return {
            "count": len(values),
            "mean": round(sum(values) / len(values), 2),
            "min": round(min(values), 2),
            "max": round(max(values), 2)
        }

if __name__ == "__main__":
    sample_csv = """student_id,name,score\n1,Aarav,85\n2,Bhavna,92\n3,Chetan,78\n4,Divya,96"""
    stats = TabularAnalyzer.analyze_numeric_column(sample_csv, "score")
    print("CSV Score Statistics:", stats)
