"""Friendly Robot Bread entry.

Writes the picture of a tiny flour-dusted kitchen robot proudly holding a
hilariously lopsided sourdough loaf to /output/entry.png, as the bounty
requires. The picture itself is robot.jpg beside this file (1024x1024 JPEG,
under the 1 MiB gate cap); the gate accepts a whole PNG or JPEG there.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "robot.jpg")
    if not os.path.isfile(source) or os.path.getsize(source) > 1048576:
        print("robot.jpg is missing or over the 1 MiB gate cap", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
