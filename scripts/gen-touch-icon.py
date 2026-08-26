#!/usr/bin/env python3
"""Write ui/apple-touch-icon.png (180×180) for iOS Add to Home Screen."""
from __future__ import annotations

import struct
import zlib
from pathlib import Path

SIZE = 180
OUT = Path(__file__).resolve().parents[1] / "ui" / "apple-touch-icon.png"


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def pixel(x: int, y: int) -> tuple[int, int, int]:
    t = (x + y) / (2 * (SIZE - 1))
    r = int(lerp(0x7E, 0x1B, t))
    g = int(lerp(0xE0, 0x3D, t))
    b = int(lerp(0xC8, 0x36, t))
    dx = x - SIZE * 0.30
    dy = y - SIZE * 0.30
    if dx * dx + dy * dy <= (SIZE * 0.12) ** 2:
        return (255, 255, 255)
    return (r, g, b)


def png_rgba(width: int, height: int) -> bytes:
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            r, g, b = pixel(x, y)
            raw.extend((r, g, b, 255))

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + chunk(b"IEND", b"")
    )


def main() -> None:
    OUT.write_bytes(png_rgba(SIZE, SIZE))
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
