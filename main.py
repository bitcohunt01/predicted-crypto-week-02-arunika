"""Sandbox entrypoint for Arunika Crypto Quality (predicted-crypto-week-02).

Offline and secret-free by design: copy the bind receipt PREDICTED.json
from the repository root (/bot in the sandbox) to /output/PREDICTED.json,
byte for byte. The live crypto bot is bot.py on the entrant's own machine.
"""

import json
import os
import shutil
import sys


def validate_receipt(path):
    """Return an error string if the bind receipt is unusable, else None.

    A truncated or hand-edited PREDICTED.json would otherwise be copied
    to /output silently and only fail later at grading/bind time, where
    the cause is invisible. Fail here, before copying, with the reason.
    """
    try:
        with open(path, "rb") as fh:
            receipt = json.loads(fh.read().decode("utf-8"))
    except OSError as exc:
        return "PREDICTED.json unreadable: %s" % exc
    except (UnicodeDecodeError, ValueError) as exc:
        return "PREDICTED.json is not valid JSON: %s" % exc
    if not isinstance(receipt, dict):
        return "PREDICTED.json must be a JSON object, got %s" % type(receipt).__name__
    if not isinstance(receipt.get("handle"), str) or not receipt["handle"]:
        return "PREDICTED.json missing required field(s): handle"
    order = receipt.get("order")
    if not isinstance(order, dict):
        return "PREDICTED.json order must be an object with id and client_order_id"
    missing = ["order." + k for k in ("id", "client_order_id")
               if not isinstance(order.get(k), str) or not order.get(k)]
    if missing:
        return "PREDICTED.json missing required field(s): %s" % ", ".join(missing)
    return None


def main():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(bot_dir):
        # Local dry-run from a plain checkout; sandbox /bot wins if present.
        bot_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(bot_dir, "PREDICTED.json")
    problem = validate_receipt(source)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    try:
        shutil.copyfile(source, os.path.join(output_dir, "PREDICTED.json"))
    except OSError as exc:
        print("PREDICTED.json copy failed: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
