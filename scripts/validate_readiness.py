import json
import sys
from pathlib import Path


def main(path):
    matrix = json.loads(Path(path).read_text(encoding="utf-8"))
    required = set(matrix.get("required_domains", []))
    present = {item.get("domain") for item in matrix.get("controls", [])}
    missing = sorted(required - present)

    print(f"Project: {matrix.get('project')}")
    print(f"Required domains: {len(required)}")
    print(f"Mapped controls: {len(present)}")

    if missing:
        print("Missing domains:")
        for domain in missing:
            print(f"- {domain}")
        return 1

    print("PASS: readiness matrix includes all required PCI-DSS readiness domains")
    return 0


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "readiness-matrix.json"
    raise SystemExit(main(target))
