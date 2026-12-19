import sys


def _expand(front, dist, other, depth, blocked, width):
    nd = depth + 1
    nxt = []
    append = nxt.append
    best = -1
    for p in front:
        q = p - 1
        if not blocked[q] and dist[q] < 0:
            o = other[q]
            if o >= 0:
                total = nd + o
                if best < 0 or total < best:
                    best = total
            else:
                dist[q] = nd
                append(q)
        q = p + 1
        if not blocked[q] and dist[q] < 0:
            o = other[q]
            if o >= 0:
                total = nd + o
                if best < 0 or total < best:
                    best = total
            else:
                dist[q] = nd
                append(q)
        q = p - width
        if not blocked[q] and dist[q] < 0:
            o = other[q]
            if o >= 0:
                total = nd + o
                if best < 0 or total < best:
                    best = total
            else:
                dist[q] = nd
                append(q)
        q = p + width
        if not blocked[q] and dist[q] < 0:
            o = other[q]
            if o >= 0:
                total = nd + o
                if best < 0 or total < best:
                    best = total
            else:
                dist[q] = nd
                append(q)
    return nxt, best


def solve() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        print(-1)
        return
    lines = [line.strip() for line in data.splitlines()]
    lines = [line for line in lines if line]
    if lines:
        head = lines[0].replace(b" ", b"").replace(b"\t", b"")
        if head.isdigit():
            lines = lines[1:]
    if not lines:
        print(-1)
        return
    rows = []
    for line in lines:
        if b" " in line or b"\t" in line:
            line = line.replace(b" ", b"").replace(b"\t", b"")
        rows.append(line)
    w = max(map(len, rows))
    h = len(rows)
    width = w + 2
    blocked = bytearray(b"\x01" * (width * (h + 2)))
    table = bytes(1 if i == 35 else 0 for i in range(256))
    start = goal = -1
    for i, row in enumerate(rows):
        if len(row) < w:
            row = row + b"#" * (w - len(row))
        base = (i + 1) * width + 1
        blocked[base:base + w] = row.translate(table)
        if start < 0:
            j = row.find(83)
            if j >= 0:
                start = base + j
        if goal < 0:
            j = row.find(71)
            if j >= 0:
                goal = base + j
    if start < 0 or goal < 0:
        print(-1)
        return
    if start == goal:
        print(0)
        return
    n = len(blocked)
    dist_f = [-1] * n
    dist_b = [-1] * n
    dist_f[start] = 0
    dist_b[goal] = 0
    front_f = [start]
    front_b = [goal]
    depth_f = depth_b = 0
    answer = -1
    while front_f and front_b:
        if len(front_f) <= len(front_b):
            front_f, answer = _expand(front_f, dist_f, dist_b, depth_f, blocked, width)
            depth_f += 1
        else:
            front_b, answer = _expand(front_b, dist_b, dist_f, depth_b, blocked, width)
            depth_b += 1
        if answer >= 0:
            break
    print(answer)


if __name__ == "__main__":
    solve()
