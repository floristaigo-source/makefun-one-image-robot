"""Write the prepared 1024x1024 robot-baking-bread entry image."""

import base64
from pathlib import Path

source = Path(__file__).parent / "assets" / "entry.b64"
destination = Path("/output/entry.png")
destination.parent.mkdir(parents=True, exist_ok=True)
image = base64.b64decode(source.read_text())
if not image.startswith(b"\x89PNG\r\n\x1a\n"):
    raise ValueError("entry asset is not a PNG image")
destination.write_bytes(image)
