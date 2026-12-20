import sys
from array import array

def solve() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        print(-1); return
    rows = [ln.strip() for ln in data.splitlines()]
    rows = [ln.replace(b' ', b'').replace(b'\t', b'') for ln in rows if ln.strip()]
    if rows and rows[0].isdigit():
        rows = rows[1:]
    if not rows:
        print(-1); return
    w = max(map(len, rows)); h = len(rows); width = w + 2
    blocked = bytearray(b'\x01' * (width * (h + 2)))
    table = bytes(1 if i == 35 else 0 for i in range(256))
    start = goal = -1
    for i, row in enumerate(rows):
        if len(row) < w:
            row = row + b'#' * (w - len(row))
        base = (i + 1) * width + 1
        blocked[base:base+w] = row.translate(table)
        if start < 0:
            j = row.find(83)
            if j >= 0: start = base + j
        if goal < 0:
            j = row.find(71)
            if j >= 0: goal = base + j
    if start < 0 or goal < 0:
        print(-1); return
    n = len(blocked)
    dist_f = array('i', [-1]) * n
    dist_b = array('i', [-1]) * n
    dist_f[start] = 0; dist_b[goal] = 0
    front_f = [start]; front_b = [goal]
    depth_f = depth_b = 0
    answer = -1
    while front_f and front_b and answer < 0:
        if len(front_f) <= len(front_b):
            front, dist, other, depth = front_f, dist_f, dist_b, depth_f
            depth_f += 1
        else:
            front, dist, other, depth = front_b, dist_b, dist_f, depth_b
            depth_b += 1
        nd = depth + 1; nxt = []; append = nxt.append
        for p in front:
            for q in (p-1, p+1, p-width, p+width):
                if not blocked[q] and dist[q] < 0:
                    o = other[q]
                    if o >= 0:
                        total = nd + o
                        if answer < 0 or total < answer: answer = total
                    else:
                        dist[q] = nd; append(q)
        if front is front_f: front_f = nxt
        else: front_b = nxt
    print(answer)

if __name__ == '__main__':
    solve()
