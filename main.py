from os import listdir, _exit

f = '/input/' + listdir('/input')[0]
data = open(f, 'rb').read().split(b'\n')
T = int(data[0])
pos = 1
out = []
# '#' -> '0', everything else ('.', 'S', 'E') -> '1'
table = bytes(48 if i == 35 else 49 for i in range(256))
for _ in range(T):
    R, C = map(int, data[pos].split())
    pos += 1
    rows = data[pos:pos + R]
    pos += R
    W = C + 2
    grid = b''.join(rows)
    s = grid.index(83)
    e = grid.index(69)
    # Padded bitboard: wall border around, one bit per cell.
    bits = b'0' * W + b''.join(
        b'0' + row.translate(table) + b'0' for row in rows
    ) + b'0' * W
    open_mask = int(bits, 2)
    total = W * (R + 2)
    r, c = divmod(s, C)
    fa = 1 << (total - 1 - ((r + 1) * W + c + 1))
    r, c = divmod(e, C)
    fb = 1 << (total - 1 - ((r + 1) * W + c + 1))
    va = fa
    vb = fb
    da = db = 0
    ans = -1
    while fa and fb:
        if fa & fb:
            ans = da + db
            break
        # Expand the smaller frontier one level.
        if fa.bit_count() <= fb.bit_count():
            fa = ((fa << 1) | (fa >> 1) | (fa << W) | (fa >> W)) & open_mask & ~va
            va |= fa
            da += 1
            if fa & fb:
                ans = da + db
                break
        else:
            fb = ((fb << 1) | (fb >> 1) | (fb << W) | (fb >> W)) & open_mask & ~vb
            vb |= fb
            db += 1
            if fa & fb:
                ans = da + db
                break
    out.append(ans)

g = open(f.replace('input', 'output').replace('.in', '.out'), 'w')
g.write('\n'.join(map(str, out)))
g.close()
_exit(0)
