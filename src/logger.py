import datetime
from pathlib import Path

log_path = Path("../results/log.txt")
log_path.write_text("")

def log(message):
    ct = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with log_path.open("a", encoding="utf-8") as f:
        f.write(f"[{ct}] {message}\n")
