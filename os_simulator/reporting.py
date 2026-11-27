"""Text, CSV and chart reporting."""
import csv
from pathlib import Path

def write_csv(rows, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

def write_summary(results, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["OS RESOURCE MANAGER - PERFORMANCE SUMMARY", "=" * 48]
    for name, result in results.items():
        lines.append(f"{name}:")
        for key, value in result.items():
            if key != "gantt":
                lines.append(f"  {key}: {value}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

def create_chart(results, path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return False
    names = list(results)
    values = [results[n]["average_waiting"] for n in names]
    plt.figure(figsize=(7, 4))
    plt.bar(names, values)
    plt.ylabel("Average waiting time (time units)")
    plt.title("CPU Scheduling Algorithm Comparison")
    plt.tight_layout()
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(path, dpi=150)
    plt.close()
    return True
