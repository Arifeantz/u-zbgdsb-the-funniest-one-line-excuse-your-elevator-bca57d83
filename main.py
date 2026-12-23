from pathlib import Path

LINE = (
    "I stopped between 6 and 7: Dale hammered CLOSE DOOR 31 times "
    "while Mrs. Park hurried with her walker; she is his mother-in-law, "
    "and 7 is her bridge club."
)

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
