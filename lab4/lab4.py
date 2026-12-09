"""Run all Lab 4 tasks."""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).parent


def main() -> None:
    for task_file in ("task1.py", "task2.py", "task3.py", "task4.py", "report.py"):
        subprocess.run([sys.executable, str(ROOT / task_file)], check=True)
    print("All Lab 4 tasks complete.")


if __name__ == "__main__":
    main()
