import json
from datetime import datetime

def save_report(data, filename="report.json"):
    report = {
        "timestamp": str(datetime.now()),
        "results": data
    }

    with open(f"reports/{filename}", "w") as f:
        json.dump(report, f, indent=4)

    print(f"\n[+] Report saved to reports/{filename}")