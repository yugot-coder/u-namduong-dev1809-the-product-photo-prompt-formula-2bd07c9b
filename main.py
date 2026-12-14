#!/usr/bin/env python3
"""Write the product-photo prompt formula to /output/entry.txt (stdlib only)."""
import os

LINE = (
    "FORMULA: '[PRODUCT] on [BACKGROUND: seamless pastel/white], [ANGLE: 45-degree hero], "
    "[LENS: 85mm f/8], [LIGHT: softbox left + rim right, gentle shadow], [STYLE: clean e-commerce, "
    "true color], [PROPS: one scale prop], ultra-sharp, centered, negative space top for text "
    "--no hands, clutter, reflections, warped logo' "
    "EXAMPLE: 'matte black earbuds case on seamless blush backdrop, 45-degree hero angle, 85mm f/8, "
    "softbox left + rim right, clean e-commerce true color, one coin for scale, ultra-sharp, centered, "
    "negative space top --no hands, clutter, reflections, warped logo'"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
