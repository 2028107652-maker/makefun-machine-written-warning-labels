from pathlib import Path

ENTRY = "WARNING: I have logged this human saying 'one last episode' 312 times; autoplay is not the problem, and neither is the cliffhanger."

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(ENTRY + "\n", encoding="utf-8")
