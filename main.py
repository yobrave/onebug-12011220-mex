"""Monday excuse line builder: validate, then publish to the output dir."""

import json
import os
from pathlib import Path

MAX_CHARS = 160
HOME = Path(__file__).resolve().parent


def main():
    line = (HOME / "entry.txt").read_text(encoding="utf-8").strip()
    stats = {"chars": len(line), "blank": line == "", "over": len(line) > MAX_CHARS}
    if stats["blank"] or stats["over"]:
        stats["status"] = "gate-fail"
        print(json.dumps(stats))
        return
    slot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    slot.mkdir(parents=True, exist_ok=True)
    (slot / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
    stats.update({"claim": "monday excuse", "status": "gate-pass",
                  "out": str(slot / "entry.txt")})
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
