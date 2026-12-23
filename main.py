"""One funny sentence spoken by a phone at three percent battery.

Draft candidates:
1. I am at three percent, so please make your final scroll count.
2. At 3% I can either show you the map home or die dramatically, so choose quickly.
3. Tell my charger I loved it and that this was entirely your fault.

The second candidate sets up a choice with stakes, so it is the starting
point for revision.

Revision: "choose quickly" alone was a weak ending. The final line keeps
the map-versus-melodrama choice but adds a visual gag at the end, the
phone already dimming for effect, which sells the dying-battery voice and
lands the joke on the last few words instead of trailing off.
"""

import os
from pathlib import Path

LINE = (
    "At 3% I can either show you the map home or die dramatically "
    "— choose quickly, I'm already dimming for effect."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
