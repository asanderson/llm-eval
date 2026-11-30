"""Regenerate original visual smoke assets without fonts, downloads, or image dependencies."""
from __future__ import annotations

import argparse
import binascii
import hashlib
import json
from pathlib import Path
import struct
import zlib

WIDTH, HEIGHT = 384, 256
WHITE, INK = (255, 255, 255), (20, 25, 35)
RED, BLUE, GREEN = (220, 35, 40), (35, 85, 220), (20, 155, 85)
# Original 5x7 bitmap glyphs: exact pixels make the fixtures independent of installed fonts.
GLYPHS = {
    '0': ['01110', '10001', '10011', '10101', '11001', '10001', '01110'],
    '1': ['00100', '01100', '00100', '00100', '00100', '00100', '01110'],
    '2': ['01110', '10001', '00001', '00010', '00100', '01000', '11111'],
    '3': ['11110', '00001', '00001', '01110', '00001', '00001', '11110'],
    '4': ['00010', '00110', '01010', '10010', '11111', '00010', '00010'],
    '5': ['11111', '10000', '10000', '11110', '00001', '00001', '11110'],
    '6': ['01110', '10000', '10000', '11110', '10001', '10001', '01110'],
    '7': ['11111', '00001', '00010', '00100', '01000', '01000', '01000'],
    '8': ['01110', '10001', '10001', '01110', '10001', '10001', '01110'],
    '9': ['01110', '10001', '10001', '01111', '00001', '00001', '01110'],
    'A': ['01110', '10001', '10001', '11111', '10001', '10001', '10001'],
    'B': ['11110', '10001', '10001', '11110', '10001', '10001', '11110'],
    'C': ['01111', '10000', '10000', '10000', '10000', '10000', '01111'],
    'D': ['11110', '10001', '10001', '10001', '10001', '10001', '11110'],
    'E': ['11111', '10000', '10000', '11110', '10000', '10000', '11111'],
    'L': ['10000', '10000', '10000', '10000', '10000', '10000', '11111'],
    'O': ['01110', '10001', '10001', '10001', '10001', '10001', '01110'],
    'R': ['11110', '10001', '10001', '11110', '10100', '10010', '10001'],
    'T': ['11111', '00100', '00100', '00100', '00100', '00100', '00100'],
    ' ': ['00000'] * 7,
}


class Canvas:
    def __init__(self):
        self.pixels = bytearray(WHITE * (WIDTH * HEIGHT))

    def point(self, x, y, color):
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            offset = (y * WIDTH + x) * 3
            self.pixels[offset:offset + 3] = bytes(color)

    def rectangle(self, x, y, width, height, color):
        for yy in range(y, y + height):
            for xx in range(x, x + width):
                self.point(xx, yy, color)

    def circle(self, cx, cy, radius, color):
        for y in range(cy - radius, cy + radius + 1):
            for x in range(cx - radius, cx + radius + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    self.point(x, y, color)

    def triangle(self, cx, y, height, color):
        for row in range(height):
            half = row // 2
            self.rectangle(cx - half, y + row, 2 * half + 1, 1, color)

    def text(self, x, y, value, scale=4):
        for i, letter in enumerate(value):
            for yy, row in enumerate(GLYPHS[letter]):
                for xx, bit in enumerate(row):
                    if bit == '1':
                        self.rectangle(x + (i * 6 + xx) * scale, y + yy * scale, scale, scale, INK)

    def png(self):
        # Stored DEFLATE blocks avoid output differences between zlib versions/platforms.
        raw = b''.join(b'\x00' + self.pixels[y * WIDTH * 3:(y + 1) * WIDTH * 3] for y in range(HEIGHT))
        blocks = [raw[i:i + 65535] for i in range(0, len(raw), 65535)]
        compressed = b'\x78\x01' + b''.join(bytes([int(i == len(blocks) - 1)]) +
                     struct.pack('<HH', len(block), len(block) ^ 65535) + block for i, block in enumerate(blocks))
        compressed += struct.pack('>I', zlib.adler32(raw) & 0xffffffff)

        def chunk(kind, data):
            return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', binascii.crc32(kind + data) & 0xffffffff)

        return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', WIDTH, HEIGHT, 8, 2, 0, 0, 0)) +
                chunk(b'IDAT', compressed) + chunk(b'IEND', b''))


def generate(output):
    output = Path(output)
    (output / 'assets').mkdir(parents=True, exist_ok=True)
    assets = {}

    def save(name, canvas):
        raw = canvas.png()
        (output / 'assets' / name).write_bytes(raw)
        assets[name] = {'file': 'assets/' + name, 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw),
                        'mime': 'image/png', 'width': WIDTH, 'height': HEIGHT}

    canvas = Canvas()
    for x, y in ((65, 70), (180, 70), (120, 175)):
        canvas.circle(x, y, 27, RED)
    for x, y in ((275, 43), (270, 150)):
        canvas.rectangle(x, y, 56, 56, BLUE)
    save('scene-a.png', canvas)

    canvas = Canvas()
    canvas.circle(80, 75, 32, RED)
    canvas.rectangle(250, 43, 64, 64, BLUE)
    canvas.triangle(80, 150, 64, GREEN)
    save('scene-b.png', canvas)

    canvas = Canvas()
    canvas.rectangle(40, 205, 305, 3, INK)
    canvas.rectangle(40, 35, 3, 173, INK)
    for i, (label, value, color) in enumerate((('A', 7, RED), ('B', 4, BLUE), ('C', 9, GREEN))):
        x = 80 + i * 95
        canvas.rectangle(x, 205 - value * 16, 45, value * 16, color)
        canvas.text(x + 12, 205 - value * 16 - 32, str(value), 3)
        canvas.text(x + 12, 218, label, 3)
    save('scene-c.png', canvas)

    canvas = Canvas()
    canvas.rectangle(20, 20, 344, 4, INK)
    canvas.rectangle(20, 230, 344, 4, INK)
    canvas.text(48, 60, 'ORDER 4821', 4)
    canvas.text(48, 145, 'TOTAL 37', 4)
    save('scene-d.png', canvas)

    for i, x in enumerate((60, 190, 320), 1):
        canvas = Canvas()
        canvas.rectangle(190, 28, 4, 200, INK)
        canvas.circle(x, 128, 26, RED)
        save(f'scene-e-{i:02}.png', canvas)

    def frame(name, timestamp=0):
        return {**assets[name], 'timestamp_ms': timestamp}

    tasks = [
        {'id': 'count-a', 'category': 'counting', 'kind': 'image',
         'question': 'Count the red circles and blue squares. Return integer fields red_circles and blue_squares.',
         'expected': {'red_circles': 3, 'blue_squares': 2}, 'frames': [frame('scene-a.png')]},
        {'id': 'spatial-a', 'category': 'spatial', 'kind': 'image',
         'question': 'Where is the red circle relative to the blue square (left or right)? Where is the green triangle '
                     'relative to the red circle (above or below)? Return string fields circle_to_square and triangle_to_circle.',
         'expected': {'circle_to_square': 'left', 'triangle_to_circle': 'below'}, 'frames': [frame('scene-b.png')]},
        {'id': 'chart-a', 'category': 'chart', 'kind': 'image',
         'question': 'Read the labeled bar chart. Return integer fields A, B, C and string field largest naming the highest bar.',
         'expected': {'A': 7, 'B': 4, 'C': 9, 'largest': 'C'}, 'frames': [frame('scene-c.png')]},
        {'id': 'ocr-a', 'category': 'ocr', 'kind': 'image',
         'question': 'Read the order card. Return the order number as string field order and the total as integer field total.',
         'expected': {'order': '4821', 'total': 37}, 'frames': [frame('scene-d.png')]},
        {'id': 'sequence-a', 'category': 'sequence', 'kind': 'sequence',
         'question': 'These are ordered frames of one moving red circle. Return string fields direction (left or right), '
                     'start_side and end_side (left or right of the vertical line), and integer field elapsed_ms '
                     'for the interval between first and last frames.',
         'expected': {'direction': 'right', 'start_side': 'left', 'end_side': 'right', 'elapsed_ms': 2000},
         'frames': [frame(f'scene-e-{i + 1:02}.png', i * 1000) for i in range(3)]},
    ]
    suite = {'schema_version': 1, 'id': 'original-visual-v1', 'benchmark': 'original-visual-smoke-v1',
             'provenance': {'origin': 'original-generated', 'license': 'MIT',
                            'generator': 'scripts/generate_visual_fixtures.py',
                            'generator_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                            'description': 'Original geometric scenes, bitmap lettering, bar chart and ordered frames; '
                                           'deterministic harness fixtures, not representative benchmark data.'},
             'tasks': tasks}
    (output / 'original-v1.json').write_bytes((json.dumps(suite, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1] /
                        'experiments/visual-analysis/workloads')
    generate(parser.parse_args().output)
