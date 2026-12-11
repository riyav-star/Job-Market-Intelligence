"""Run the whole project: import -> SQL queries -> EDA -> models -> analysis."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for script in ["import_data.py", "run_queries.py", "eda.py", "train.py", "analyze.py", "tables.py"]:
    print(f"\n=== {script} ===", flush=True)
    extra = [a for a in sys.argv[1:] if script == "train.py"]
    subprocess.run([sys.executable, str(root / "src" / script), *extra], check=True)
