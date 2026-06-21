#!/usr/bin/env python3
"""Convert an animated GIF into an RGB565 PROGMEM header for M5GFX."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageSequence


def rgb888_to_rgb565(r: int, g: int, b: int) -> int:
    return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("gif", type=Path, help="source animated GIF")
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument("--size", type=int, default=124, help="square output size")
    parser.add_argument("--symbol", default="SALARY_CAT", help="C symbol prefix")
    parser.add_argument("--background", default="255,255,255",
                        help="RGB matte used for GIF transparency")
    return parser.parse_args()


def parse_rgb(value: str) -> tuple[int, int, int]:
    parts = [int(part.strip()) for part in value.split(",")]
    if len(parts) != 3 or any(part < 0 or part > 255 for part in parts):
        raise ValueError("--background must be r,g,b with values from 0 to 255")
    return parts[0], parts[1], parts[2]


def load_frames(path: Path, size: int, background: tuple[int, int, int]) -> list[list[int]]:
    image = Image.open(path)
    frames: list[list[int]] = []

    for frame in ImageSequence.Iterator(image):
        rgba = frame.convert("RGBA")
        matte = Image.new("RGBA", rgba.size, (*background, 255))
        matte.alpha_composite(rgba)
        rgb = matte.convert("RGB").resize((size, size), Image.Resampling.LANCZOS)
        frames.append([rgb888_to_rgb565(r, g, b) for r, g, b in rgb.getdata()])

    return frames


def write_header(output: Path, symbol: str, size: int, frames: list[list[int]]) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    symbol = symbol.upper()

    with output.open("w", encoding="ascii", newline="\n") as header:
        header.write("#pragma once\n\n")
        header.write("#include <Arduino.h>\n\n")
        header.write(f"constexpr uint16_t {symbol}_FRAME_WIDTH = {size};\n")
        header.write(f"constexpr uint16_t {symbol}_FRAME_HEIGHT = {size};\n")
        header.write(f"constexpr uint8_t {symbol}_FRAME_COUNT = {len(frames)};\n\n")

        for index, data in enumerate(frames):
            header.write(f"const uint16_t {symbol}_FRAME_{index}[] PROGMEM = {{\n")
            for offset in range(0, len(data), 12):
                chunk = data[offset:offset + 12]
                header.write("  " + ", ".join(f"0x{value:04X}" for value in chunk))
                if offset + 12 < len(data):
                    header.write(",")
                header.write("\n")
            header.write("};\n\n")

        header.write(f"const uint16_t* const {symbol}_FRAMES[] PROGMEM = {{\n")
        for index in range(len(frames)):
            header.write(f"  {symbol}_FRAME_{index}")
            header.write(",\n" if index + 1 < len(frames) else "\n")
        header.write("};\n")


def main() -> None:
    args = parse_args()
    background = parse_rgb(args.background)
    frames = load_frames(args.gif, args.size, background)
    write_header(args.output, args.symbol, args.size, frames)
    print(f"Generated {args.output} from {args.gif}: {len(frames)} frames, {args.size}x{args.size}")


if __name__ == "__main__":
    main()

