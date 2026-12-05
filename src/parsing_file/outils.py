from pathlib import Path
import json
import sys
from typing import Any


def read_json(path: Path) -> Any:
    """Read json file."""
    try:
        with path.open(encoding="UTF-8") as file:
            return json.load(file)
    except Exception as e:
        print(f"error: {e}")
        sys.exit(1)
