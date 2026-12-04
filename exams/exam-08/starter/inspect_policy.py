#!/usr/bin/env python3
"""Observer une politique Sillage. Le code 42 désigne une politique invalide."""

import json
from pathlib import Path
import sys

try:
    value = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if (not isinstance(value, dict) or set(value) != {"mode", "revision"}
            or value["mode"] != "service" or type(value["revision"]) is not int or value["revision"] != 8):
        sys.exit(42)
except (json.JSONDecodeError, FileNotFoundError):
    sys.exit(42)
print("profile=service")
