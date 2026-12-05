import glob
import json
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict

runs = sorted(glob.glob(sys.argv[1] + "/*.xml"))
failures = defaultdict(int)
passes = defaultdict(int)
for path in runs:
    for case in ET.parse(path).getroot().iter("testcase"):
        name = case.get("name")
        if case.find("failure") is not None or case.find("error") is not None:
            failures[name] += 1
        else:
            passes[name] += 1

rows = []
for name in sorted(set(failures) | set(passes)):
    total = failures[name] + passes[name]
    rows.append((name, failures[name], total, round(100 * failures[name] / total)))

table = ["| Test | Failed | Runs | Failure rate |", "|---|---|---|---|"]
for name, failed, total, rate in rows:
    table.append(f"| {name} | {failed} | {total} | {rate}% |")
open("flaky.md", "w").write("\n".join(table) + "\n")
print("\n".join(table))

flaky = [name for name, failed, total, _ in rows if failed and failed < total]
json.dump({"runs": len(runs), "flaky": flaky}, open("flaky.json", "w"))
print(f"\nflaky: {flaky or 'none'}")
