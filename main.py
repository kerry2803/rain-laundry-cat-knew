import base64
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parts = []
    for i in range(8):
        parts.append((HERE / f"data{i}.txt").read_text().strip())
    image = base64.b64decode("".join(parts))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    out.write_bytes(image)
    assert out.read_bytes() == image and image[:8] == b"\x89PNG\r\n\x1a\n"


if __name__ == "__main__":
    main()
