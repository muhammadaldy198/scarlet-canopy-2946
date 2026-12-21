# SPDX-License-Identifier: MIT
"""Write the umbrella-shield laundry picture to /output/entry.png.

One square JPEG ships beside this program. The gate accepts a whole
PNG or JPEG up to 1 MiB and 1024 by 1024 pixels, so the run copies
those bytes unchanged: deterministic, offline, standard library only,
with nothing rendered or fetched while the grader runs it.
"""

import os
import shutil


def scene_file():
    """Locate the shipped scene next to this entrypoint."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "scene.jpg")


def main():
    """Place the scene at the output path the gate reads.

    Creating the folder first keeps a bare sandbox run completing.
    """
    target = "/output/entry.png"
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(scene_file(), target)


if __name__ == "__main__":
    main()
