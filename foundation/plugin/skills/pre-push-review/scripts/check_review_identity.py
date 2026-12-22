"""Check two independent transcriptions of one immutable review identifier.

This checks text only. The review owner still establishes the authoritative
source, artifact identity and immutability.
"""
import json
import re
import sys


def main(args):
    if len(args) < 2:
        raise SystemExit("Supply the full original ID followed by an independent copy or its hex digits in eight-character groups.")
    source, *parts = args
    if not re.fullmatch(r"(?:sha256:[0-9a-fA-F]{64}|[0-9a-fA-F]{40})", source):
        raise SystemExit("Expected a sha256: digest or full Git commit ID.")
    if len(parts) == 1:
        copy = parts[0]
    else:
        if not all(re.fullmatch(r"[0-9a-fA-F]{8}", part) for part in parts):
            raise SystemExit("Each group must contain eight hexadecimal digits.")
        copy = ("sha256:" if source.startswith("sha256:") else "") + "".join(parts)
    if source != copy:
        raise SystemExit("Snapshot IDs differ. Check both against the authoritative source.")
    print(json.dumps({"candidate_snapshot": source, "final_snapshot": source}))


if __name__ == "__main__":
    main(sys.argv[1:])
