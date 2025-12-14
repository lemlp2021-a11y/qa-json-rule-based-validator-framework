import csv
from pathlib import Path

csv_path = Path("../results/test_results.csv")

def save_to_csv(passed, failed):
    total = passed + failed
    rate = (passed / total * 100) if total > 0 else 0.0
    exists = csv_path.exists()

    with open(csv_path, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)

        if not exists:
            w.writerow(['Passed', 'Failed', 'Total', 'Success Rate'])
        w.writerow([passed, failed, total, f"{rate:.2f}%"])
