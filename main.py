"""Late-for-Work Excuse — a make.fun one-liner entry by JIGATIPI.

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, defaulting to /output).
"""

import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write("Sorry I'm late — I was already here, nodding in the wrong meeting until someone asked my name.\n")
