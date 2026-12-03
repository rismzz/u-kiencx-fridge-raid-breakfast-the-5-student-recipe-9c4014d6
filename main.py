#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

"Fridge-Raid Power Toast": eggs, spinach and cheese scrambled in one
pan, piled on toast with Greek yogurt on the side. Ten minutes, one
pan plus a microwave, about 30 g protein per serving, under $5 from a
basic student fridge. Catchy name, amounts, numbered steps, protein
figure - everything the judge brief asks for. 565 characters, inside
the 1-1000 gate.
"""
import os
from pathlib import Path

TEXT = """Fridge-Raid Power Toast
10 minutes, 1 serving, about 30g protein, under $5.
You need: 2 eggs, 2 slices bread, 1/2 cup Greek yogurt, 1/2 cup frozen spinach, 1 slice cheese, salt, pepper, butter.
1. Toast the bread and melt a knob of butter in a pan on medium heat.
2. Microwave the spinach 1 minute, squeeze out the water.
3. Beat the eggs with salt and pepper, pour into the pan, stir gently until just set.
4. Fold in the spinach and tear the cheese over the top, let it melt 30 seconds.
5. Pile the eggs on the toast, dollop the yogurt on the side. Eat while hot."""


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate needs 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    assert text.isascii(), "entry must be ASCII only"
    assert "10 minutes" in text, "time claim missing"
    assert "eggs" in text.lower(), "main ingredient missing"
    assert "30g protein" in text, "protein figure missing"
    steps = [line for line in text.splitlines()
             if line[:2] in ("1.", "2.", "3.", "4.", "5.")]
    assert len(steps) == 5, f"recipe needs 5 numbered steps, found {len(steps)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
