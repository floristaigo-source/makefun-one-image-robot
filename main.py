"""Write the prepared 1024x1024 robot-baking-bread entry image."""

import base64
from pathlib import Path

source = Path(__file__).parent / "assets" / "entry.b64"
destination = Path("/output/entry.png")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_bytes(base64.b64decode(source.read_text()))
