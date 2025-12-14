import json
from pathlib import Path
from tester import test_function
from rules import RULES

json_path = Path("../data/payloads.json")
payloads = json.loads(json_path.read_text())

for p in payloads:
    test_function(p, RULES)

print("\nAll tests completed.")