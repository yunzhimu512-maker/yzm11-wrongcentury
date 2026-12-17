import os
import sys

ENTRY = "I set it for 2026, but the two-factor code arrived in 2126, so now I'm locked out of my own century.\n"

# Try primary paths first
for primary, fallback in [
    ('/output/entry.txt', './entry.txt'),
    ('/output/output.txt', './output.txt'),
]:
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, 'w', encoding='utf-8', newline='') as f:
            f.write(ENTRY)
    except Exception:
        try:
            with open(fallback, 'w', encoding='utf-8', newline='') as f:
                f.write(ENTRY)
        except Exception:
            pass

sys.exit(0)
