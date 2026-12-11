"""The tensor table of a GGUF file, read from its header only: tensor names, ggml types and shapes, never tensor data.

A GGUF file of version 2 or 3 (little-endian) starts with the magic `GGUF`, its version, its tensor count and its metadata
count. The metadata pairs follow, then one entry per tensor: its name, its number of dimensions, the dimensions, its ggml
type and the offset of its data. The data comes after the header and is not read here."""
import math
import os
import struct

# Values per block and bytes per block of each ggml type, as llama.cpp's gguf-py lists them (GGML_QUANT_SIZES) at commit
# 1579b0254527. ik_llama.cpp numbers the types it shares with llama.cpp the same way; its own types (ids above 43, and
# I2_S at 36) are not here, so a tensor of one of them has no size.
TYPE_SIZES = {
    0: (1, 4), 1: (1, 2), 2: (32, 18), 3: (32, 20), 6: (32, 22), 7: (32, 24), 8: (32, 34), 9: (32, 36),      # F32 F16 Q4_0 Q4_1 Q5_0 Q5_1 Q8_0 Q8_1
    10: (256, 84), 11: (256, 110), 12: (256, 144), 13: (256, 176), 14: (256, 210), 15: (256, 292),           # Q2_K Q3_K Q4_K Q5_K Q6_K Q8_K
    16: (256, 66), 17: (256, 74), 18: (256, 98), 19: (256, 50), 20: (32, 18), 21: (256, 110),                # IQ2_XXS IQ2_XS IQ3_XXS IQ1_S IQ4_NL IQ3_S
    22: (256, 82), 23: (256, 136), 24: (1, 1), 25: (1, 2), 26: (1, 4), 27: (1, 8), 28: (1, 8),               # IQ2_S IQ4_XS I8 I16 I32 I64 F64
    29: (256, 56), 30: (1, 2), 34: (256, 54), 35: (256, 66), 39: (32, 17), 40: (64, 36), 41: (128, 18),      # IQ1_M BF16 TQ1_0 TQ2_0 MXFP4 NVFP4 Q1_0
    42: (64, 18), 43: (1, 1),                                                                                 # Q2_0 F8_E4M3
}
VALUE_SIZES = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 10: 8, 11: 8, 12: 8}      # metadata value types of fixed size
STRING, ARRAY = 8, 9
MAX_DIMS = 4      # GGML_MAX_DIMS
MAX_NESTING = 4   # arrays of arrays: the readers of llama.cpp accept none; a deeper header is refused, not recursed into


def tensors(path):
    """{name: (ggml type id, shape)} of every tensor of a GGUF file, from its header.

    ValueError when the file is not a GGUF of version 2 or 3, or its header is cut short or malformed."""
    with open(path, 'rb') as stream:
        end = os.fstat(stream.fileno()).st_size

        def read(size):
            data = stream.read(size)
            if len(data) != size:
                raise ValueError('The GGUF header ends early')
            return data

        def number(code):
            return struct.unpack('<' + code, read(struct.calcsize(code)))[0]

        def skip(size):
            if size > end - stream.tell():
                raise ValueError('The GGUF header ends early')
            stream.seek(size, os.SEEK_CUR)

        def value(kind, depth=0):
            if kind in VALUE_SIZES:
                skip(VALUE_SIZES[kind])
            elif kind == STRING:
                skip(number('Q'))
            elif kind == ARRAY and depth < MAX_NESTING:
                inner, count = number('I'), number('Q')
                if inner in VALUE_SIZES:
                    skip(VALUE_SIZES[inner] * count)
                else:
                    for _ in range(count):      # each element is at least 8 bytes long, so a false count ends at the file's end
                        value(inner, depth + 1)
            else:
                raise ValueError(f'GGUF metadata value of unknown type {kind}')

        if read(4) != b'GGUF':
            raise ValueError('Not a GGUF file')
        version = number('I')
        if version not in (2, 3):
            raise ValueError(f'GGUF version {version} is not read')
        count, pairs = number('Q'), number('Q')
        for _ in range(pairs):
            skip(number('Q'))      # the key
            value(number('I'))
        table = {}
        for _ in range(count):
            size = number('Q')
            if size > end - stream.tell():
                raise ValueError('The GGUF header ends early')
            name = read(size).decode('utf-8', errors='replace')
            dims = number('I')
            if not 0 < dims <= MAX_DIMS:
                raise ValueError(f'GGUF tensor {name} has {dims} dimensions')
            shape = tuple(number('Q') for _ in range(dims))
            kind = number('I')
            number('Q')      # the offset of the data
            if name in table:
                raise ValueError(f'GGUF tensor {name} is listed twice')
            table[name] = (kind, shape)
        return table


def nbytes(kind, shape):
    """Bytes of the data of a tensor of this ggml type and shape, as ggml counts them; None for a type that TYPE_SIZES does
    not hold. ValueError when a row is not a whole number of blocks."""
    if kind not in TYPE_SIZES:
        return None
    block, size = TYPE_SIZES[kind]
    if shape[0] % block:
        raise ValueError(f'A row of {shape[0]} values is not a whole number of blocks of {block}')
    return math.prod(shape) // block * size
