import os
from pathlib import Path


def build_entry() -> str:
    fragments = (
        "I asked my AI to remind me to buy milk;",
        " it now knows my sleep cycle, my blood type,",
        " and why I cried by the oat milk.",
    )
    return "".join(fragments)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(build_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
