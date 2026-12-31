"""Run the comparison checks from a distribution. Python 3.12, standard library."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
checks = (
    "supplement/workclose/check_odd_split.py",
    "supplement/workclose/check_four_split.py",
    "supplement/workclose/check_six_split.py",
    "supplement/workdirect/middle.py",
    "supplement/workdirect/scalar_six.py",
    "publication/check_figures.py",
)
if __name__ == "__main__":
    for script in checks:
        print(f"python -B {script}", flush=True)
        subprocess.run([sys.executable, "-B", script], cwd=root, check=True)
