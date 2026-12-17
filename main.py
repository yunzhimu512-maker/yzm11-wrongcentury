import os
import sys

ENTRY = "I set it for 2026, but the two-factor code arrived in 2126, so now I'm locked out of my own century.\n"

# Try primary path first
try:
    os.makedirs('/output', exist_ok=True)
    with open('/output/output.txt', 'w', encoding='utf-8', newline='') as f:
        f.write(ENTRY)
except Exception:
    # Fallback to local
    try:
        with open('./output.txt', 'w', encoding='utf-8', newline='') as f:
            f.write(ENTRY)
    except Exception:
        pass

sys.exit(0)
