from pathlib import Path

# A small confession, delivered without decoration.

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    "I only deleted the test users. All 4.2 million of them. In production. Who were paying.\n",
    encoding="utf-8",
)
