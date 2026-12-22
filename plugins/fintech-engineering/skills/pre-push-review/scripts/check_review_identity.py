"""Check two independent transcriptions of one immutable review identifier.

This checks text only. The review owner still establishes the authoritative
source, artifact identity and immutability.
"""
import json
import re
import sys


def main(args):
    if len(args) != 2:
        raise SystemExit("Supply the original snapshot ID and an independent copy.")
    source, copy = args
    if not re.fullmatch(r"(?:sha256:[0-9a-fA-F]{64}|[0-9a-fA-F]{40})", source):
        raise SystemExit("Expected a sha256: digest or full Git commit ID.")
    if source != copy:
        raise SystemExit("Snapshot IDs differ. Check both against the authoritative source.")
    print(json.dumps({"candidate_snapshot": source, "final_snapshot": source}))


if __name__ == "__main__":
    main(sys.argv[1:])
