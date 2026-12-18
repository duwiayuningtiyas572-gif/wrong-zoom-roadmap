import os
from pathlib import Path

ENTRY = (
    "Sorry, I gave my full update in the wrong Zoom, "
    "so three strangers now know next quarter's roadmap."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
