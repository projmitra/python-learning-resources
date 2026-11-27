"""
Optional Module: Matplotlib Data Visualization
Demonstrating figure creation, subplots, bar charts, and saving plots headlessly.
"""
import os
import matplotlib
matplotlib.use("Agg") # Non-interactive headless backend
import matplotlib.pyplot as plt

def generate_sample_figure(output_path: str = "sample_chart.png") -> str:
    categories = ["GenAI", "NLP", "Vision", "ML", "DevOps"]
    counts = [25, 20, 18, 22, 15]
    
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=100)
    bars = ax.bar(categories, counts, color="#0284C7", edgecolor="#0369A1", width=0.6)
    
    ax.set_title("Capstone Project Inquiries by Domain", fontsize=12, fontweight="bold", pad=12)
    ax.set_ylabel("Inquiry Volume", fontsize=10)
    ax.set_ylim(0, 30)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.6, str(yval), ha="center", va="bottom", fontsize=9)
    
    plt.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)
    return output_path

if __name__ == "__main__":
    out_file = "test_chart.png"
    saved = generate_sample_figure(out_file)
    print("Matplotlib Figure Generated:", saved, f"({os.path.getsize(saved)} bytes)")
    if os.path.exists(out_file):
        os.remove(out_file)
