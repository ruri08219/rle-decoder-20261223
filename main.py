from os import read, write

chunks = []
while chunk := read(0, 65536):
    chunks.append(chunk)
d = b''.join(chunks)
# Two C-level translate/split passes separate the letters from the counts;
# map(bytes.__mul__, ...) then expands every run without a Python loop.
out = memoryview(b''.join(map(
    bytes.__mul__,
    d.translate(bytes.maketrans(b'0123456789', b'          ')).split(),
    map(int, d.translate(bytes.maketrans(
        b'abcdefghijklmnopqrstuvwxyz', b'                          ')).split()),
)))
while out:
    out = out[write(1, out):]
